import functools
import os.path
import re
import signal
import sys
import tempfile
import pybase64
from queue import Queue
from typing import Optional, List

import click
from ovos_audio.audio import AudioService
from ovos_audio.playback import PlaybackThread as _PT
from ovos_bus_client.message import Message
from ovos_bus_client.session import Session
from ovos_config import Configuration
from ovos_plugin_manager.microphone import OVOSMicrophoneFactory, Microphone
from ovos_plugin_manager.transformer_services import (AudioTransformersService)
from ovos_plugin_manager.vad import OVOSVADFactory, VADEngine
from ovos_utils.fakebus import FakeBus
from ovos_utils.log import LOG
from ovos_utils.sound import play_audio

from hivemind_bus_client.client import HiveMessageBusClient, BinaryDataCallbacks
from hivemind_bus_client.exceptions import HandshakeNotComplete
from hivemind_bus_client.identity import NodeIdentity
from hivemind_bus_client.message import HiveMessage, HiveMessageType
from hivemind_bus_client.serialization import HiveMindBinaryPayloadType


class PlaybackThread(_PT):
    # TODO - send PR to ovos-audio adding util method
    def put(self, wav: str,
            visemes: Optional[List[str]] = None,
            listen: bool = False,
            tts_id: Optional[str] = None,
            message: Optional[Message] = None):
        message = message or Message("")
        # queue audio for playback
        self.queue.put(
            (wav, visemes, listen, tts_id, message)
        )

    def _play(self):
        path = self._now_playing[0]
        try:
            super()._play()
        finally:
            _discard_audio(path)


@functools.cache
def _audio_dir() -> tempfile.TemporaryDirectory:
    """The audio directory of this process, removed at exit."""
    return tempfile.TemporaryDirectory(prefix="hivemind-audio-")


def _store_audio(data: bytes, file_name: Optional[str] = None) -> str:
    """Save received audio in a new file and return the path.

    Only the extension comes from ``file_name``. Each answer has its own
    file, so the playback thread can delete it.
    """
    ext = os.path.splitext(file_name or "")[1]
    if not re.fullmatch(r"\.[A-Za-z0-9]{1,5}", ext):
        ext = ".wav"
    if not os.path.isdir(_audio_dir().name):  # a tmp cleaner removed it
        _audio_dir.cache_clear()
    fd, path = tempfile.mkstemp(suffix=ext, dir=_audio_dir().name)
    with os.fdopen(fd, "wb") as f:
        f.write(data)
    return path


def _discard_audio(path: str):
    """Delete a received file that was played or dropped."""
    if os.path.dirname(path) == _audio_dir().name:
        try:
            os.remove(path)
        except FileNotFoundError:
            pass


class TTSHandler(BinaryDataCallbacks):
    def __init__(self, playback: PlaybackThread):
        self.playback: PlaybackThread = playback
        super().__init__()

    def handle_receive_tts(self, bin_data: bytes,
                           utterance: str,
                           lang: str,
                           file_name: str):
        LOG.info(f"Received TTS: {file_name}")
        wav = _store_audio(bin_data, file_name)

        # queue audio for playback; the playback thread runs the tts_transformers
        m = Message("speak", {"utterance": utterance, "lang": lang},
                    {"lang": lang})
        # message is optional, allows G2P plugin to create mouth movements if configured
        self.playback.put(wav, message=m)


class HiveMindMicrophoneClient:

    def __init__(self, prefer_b64=False, enable_media=True,
                 site_id: Optional[str] = None, **kwargs):
        """
        Initialize the HiveMindMicrophoneClient: configure messaging, playback, microphone, VAD, optional media service, event handlers, and auxiliary services.
        
        Parameters:
            prefer_b64 (bool): If True, prefer base64-encoded audio for TTS responses.
            enable_media (bool): If True, attempt to initialize an AudioService for media playback; failure disables media support.
            site_id (Optional[str]): Site of this connection; the identity gives it when None.
            **kwargs: Additional keyword arguments forwarded to the HiveMessageBusClient constructor (e.g., connection credentials and identity).
        
        Notes:
            - Creates an internal FakeBus bound to a Session and a PlaybackThread for local audio playback.
            - Instantiates a HiveMessageBusClient with a TTS handler and waits for it to connect.
            - Creates microphone and VAD engine instances and registers handlers for recognizer, TTS, playback, and utterance events.
            - Attempts to initialize PHAL and starts it if available; if PHAL is not importable it is set to None.
            - Sets instance attributes: prefer_b64, playback, hm_bus, mic, vad, audio, running, and phal.
        """
        self.prefer_b64 = prefer_b64
        internal = FakeBus(session=Session())
        self.playback: PlaybackThread = PlaybackThread(bus=internal,
                                                       queue=Queue())
        # transformer pipelines: config-gated and opt-in via this device's
        # mycroft.conf "audio_transformers" section; the playback thread reads
        # "tts_transformers" itself.
        # NOTE: if the hivemind server also enables the same pipeline, audio
        # gets processed twice — enable each plugin on exactly one side.
        self.audio_transformers = AudioTransformersService(
            config=Configuration().get("audio_transformers") or {})
        self.hm_bus = HiveMessageBusClient(
            bin_callbacks=TTSHandler(self.playback),
            internal_bus=internal, **kwargs)
        self.hm_bus.connect(site_id=site_id)
        self.hm_bus.connected_event.wait()
        LOG.info("== connected to HiveMind")
        self.mic: Microphone = OVOSMicrophoneFactory.create()
        self.vad: VADEngine = OVOSVADFactory.create()
        self.audio: Optional[AudioService] = None
        if enable_media:
            try:
                self.audio = AudioService(bus=internal, validate_source=False)
                LOG.info("Media playback support enabled")
            except Exception as e:
                LOG.error(f"Failed to initialize AudioService: {e}")
                LOG.warning("Media playback support will be disabled")
        self.running = False
        self._denied = set()
        self.hm_bus.on_mycroft("hive.policy.denied", self.handle_policy_denied)
        self.hm_bus.on_mycroft("recognizer_loop:wakeword", self.handle_ww)
        self.hm_bus.on_mycroft("recognizer_loop:record_begin", self.handle_rec_start)
        self.hm_bus.on_mycroft("recognizer_loop:record_end", self.handle_rec_end)
        self.hm_bus.on_mycroft("recognizer_loop:utterance", self.handle_utt)
        self.hm_bus.on_mycroft("recognizer_loop:speech.recognition.unknown", self.handle_stt_error)
        self.hm_bus.on_mycroft("mycroft.audio.play_sound", self.handle_sound)
        self.hm_bus.on_mycroft("speak", self.handle_speak)
        self.hm_bus.on_mycroft("speak:b64_audio.response", self.handle_speak_b64)
        self.hm_bus.on_mycroft("ovos.utterance.handled", self.handle_complete)
        try:
            from ovos_PHAL.service import PHAL
            self.phal = PHAL(bus=self.hm_bus)
            self.phal.start()
        except ImportError:
            LOG.warning("PHAL is not available")
            self.phal = None

    def handle_policy_denied(self, message: Message):
        """Log each kind of refusal by the server one time."""
        data = message.data or {}
        denied_type = data.get("denied_type") or "unknown"
        code = data.get("code") or "unknown"
        if (denied_type, code) in self._denied:
            return
        self._denied.add((denied_type, code))
        hint = ""
        if code == "acl_disallowed_type" and denied_type == "binary":
            hint = (". The server takes no audio from a client with no allowed message type. "
                    "Allow the types of this client with: hivemind-core allow-msg <type> <node id>")
        elif code == "acl_disallowed_type":
            hint = f". Allow it on the server with: hivemind-core allow-msg {denied_type} <node id>"
        LOG.warning(f"hivemind-core denied '{denied_type}' (code={code}): "
                    f"{data.get('reason') or 'no reason given'}{hint}")

    def handle_stt_error(self, message: Message):
        LOG.error("STT ERROR - transcription failed!")

    def handle_sound(self, message: Message):
        LOG.debug(f"PLAY SOUND: {message.data}")
        uri: str = message.data["uri"]
        if not os.path.isfile(uri):
            if uri.startswith("snd"):
                resolved = f"{os.path.dirname(__file__)}/res/{uri}"
                if os.path.isfile(resolved):
                    uri = resolved
        if not os.path.isfile(uri):
            LOG.error(f"unknown sound file: {uri}")
            return
        play_audio(uri)

    def handle_ww(self, message: Message):
        LOG.info(f"WAKE WORD: {message.data}")

    def handle_utt(self, message: Message):
        LOG.info(f"UTTERANCE: {message.data}")

    def handle_rec_start(self, message: Message):
        LOG.debug("STT BEGIN")

    def handle_rec_end(self, message: Message):
        LOG.debug("STT END")

    def handle_speak(self, message: Message):
        LOG.info(f"SPEAK: {message.data['utterance']}")
        if self.prefer_b64:
            m = message.reply("speak:b64_audio", message.data)
        else:
            m = message.reply("speak:synth", message.data)
        self.hm_bus.emit(HiveMessage(HiveMessageType.BUS, payload=m))
        LOG.debug("Requested TTS audio")

    def handle_speak_b64(self, message: Message):
        LOG.debug("TTS base64 encoded audio received")  # TODO - support binary transport too
        b64data = message.data["audio"]
        utt = message.data["utterance"]
        if not b64data:
            LOG.error(f"The server could not synthesize: {utt}")
            return
        audio_file = _store_audio(pybase64.b64decode(b64data))
        LOG.info(f"TTS: {audio_file}")
        if message.data.get("lang"):
            message.context["lang"] = message.data["lang"]
        self.playback.put(audio_file,
                          listen=message.data.get("listen"),
                          message=message)

    def handle_complete(self, message: Message):
        LOG.info("UTTERANCE HANDLED!")

    def run(self):
        self.running = True
        self.mic.start()
        self.playback.start()

        chunk_duration = self.mic.chunk_size / self.mic.sample_rate  # time (in seconds) per chunk
        audio_metadata = {"sample_rate": self.mic.sample_rate, "sample_width": self.mic.sample_width}
        total_silence_duration = 0.0  # in seconds
        in_speech = False
        max_silence_duration = 6  # silence duration limit in seconds
        link_down = False
        LOG.info("Listener Loop Started")
        while self.running:
            chunk = self.mic.read_chunk()
            if chunk is None:
                continue

            is_silence = self.vad.is_silence(chunk)
            if is_silence:
                total_silence_duration += chunk_duration

            # got speech data
            if not is_silence:
                total_silence_duration = 0  # reset silence duration when speech is detected
                if not in_speech:
                    LOG.info("Speech start, initiating audio transmission")
                    in_speech = True

            if in_speech:
                if self.audio_transformers.plugins:
                    # client-side audio transformers (e.g. denoise) applied
                    # per chunk before streaming to the server
                    chunk, _ = self.audio_transformers.transform(chunk)
                try:
                    # emit() waits 10 s for a handshake, and the microphone
                    # queue grows meanwhile, so the audio goes out late
                    if not self.hm_bus.handshake_event.is_set():
                        raise HandshakeNotComplete("no session")
                    self.hm_bus.emit(
                        HiveMessage(msg_type=HiveMessageType.BINARY, payload=chunk,
                                    metadata=audio_metadata),
                        binary_type=HiveMindBinaryPayloadType.RAW_AUDIO
                    )
                    link_down = False
                except (OSError, RuntimeError, ValueError) as e:
                    # OSError: the socket drops under the send
                    # refused for good: end, so that the service manager restarts
                    if self.hm_bus.stopping:
                        raise
                    # no link or no session: drop the chunk, the client reconnects.
                    # The exception text can carry the whole chunk, so log its type
                    if not link_down:
                        LOG.warning(f"audio is not sent until the link is back ({type(e).__name__})")
                        link_down = True
                # reached the max allowed silence time, stop sending audio
                if total_silence_duration >= max_silence_duration:
                    in_speech = False
                    LOG.info(f"No speech for {max_silence_duration} seconds, stopping audio transmission")

        self.running = False

    def stop(self):
        self.running = False
        if self.phal:
            self.phal.shutdown()
        self.playback.shutdown()
        self.mic.stop()


@click.command()
@click.option("--key", help="HiveMind access key (default read from identity file)", type=str, default="")
@click.option("--password", help="HiveMind password (default read from identity file)", type=str, default="")
@click.option("--host", help="HiveMind host (default read from identity file)", type=str, default="")
@click.option("--port", help="HiveMind port number (default read from identity file or 5678)", type=int, required=False)
@click.option("--siteid", help="location identifier for message.context  (default read from identity file)", type=str,
              default="")
def run(key: str, password: str, host: str, port: int, siteid: str):
    identity = NodeIdentity(app_name="mic-satellite")
    password = password or identity.password
    key = key or identity.access_key
    host = host or identity.default_master
    siteid = siteid or identity.site_id or "unknown"
    port = port or identity.default_port or 5678

    if host and not host.startswith("ws://") and not host.startswith("wss://"):
        host = "ws://" + host

    if not key or not password or not host:
        raise RuntimeError("NodeIdentity not set, please pass key/password/host or "
                           "call 'hivemind-client --app mic-satellite set-identity'")

    # systemd and Docker stop the satellite with SIGTERM
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    h = None
    try:
        h = HiveMindMicrophoneClient(key=key, host=host, port=port,
                                     password=password, identity=identity,
                                     site_id=siteid)
        h.run()
    finally:
        try:
            if h:
                h.stop()
                h.hm_bus.close()
        finally:
            _audio_dir().cleanup()


if __name__ == "__main__":
    run()