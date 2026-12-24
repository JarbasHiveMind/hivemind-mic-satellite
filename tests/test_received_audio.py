"""Audio that the satellite receives: where it goes and who transforms it."""
import glob
import os
import signal
import subprocess
import sys
import uuid
from queue import Queue
from unittest.mock import patch

import ovos_audio.playback
import ovos_audio.transformers
import pybase64
import pytest
from ovos_bus_client.message import Message
from ovos_plugin_manager.transformer_services import TTSTransformersService as OPMTransformers
from ovos_utils.fakebus import FakeBus

import hivemind_mic_sat


@pytest.fixture
def transforms(monkeypatch):
    """A stand-in TTS transformer plugin, configured for every consumer."""
    calls = []

    class StandIn:
        name = "stand-in"
        priority = 50

        def __init__(self, *args, **kwargs):
            pass

        def bind(self, bus=None):
            pass

        def transform(self, wav_file, context=None):
            calls.append((wav_file, (context or {}).get("lang")))
            return wav_file, context or {}

        def shutdown(self):
            pass

    finder = lambda: {"stand-in": StandIn}
    config = lambda: {"tts_transformers": {"stand-in": {}}}
    monkeypatch.setattr(ovos_audio.transformers, "find_tts_transformer_plugins", finder)
    monkeypatch.setattr(ovos_audio.transformers, "Configuration", config)
    monkeypatch.setattr(OPMTransformers, "plugin_finder", staticmethod(finder))
    monkeypatch.setattr(hivemind_mic_sat, "Configuration", config)
    return calls


def _play(thread, queue):
    thread._now_playing = queue.get(timeout=5)
    with patch.object(ovos_audio.playback, "play_audio"):
        thread._play()


def _check_stored(path, sent_name, data, extension):
    assert os.path.dirname(path) not in ("/tmp", "")
    assert os.path.basename(path) != sent_name
    assert os.path.splitext(path)[1] == extension
    assert os.stat(os.path.dirname(path)).st_mode & 0o077 == 0
    with open(path, "rb") as f:
        assert f.read() == data


@pytest.fixture
def sent_name():
    name = f"answer-{uuid.uuid4().hex}"
    yield name
    for leftover in glob.glob(f"/tmp/{name}*"):
        os.remove(leftover)


def _satellite():
    """The receive paths of a satellite, with its real playback thread."""
    queue = Queue()
    playback = hivemind_mic_sat.PlaybackThread(bus=FakeBus(), queue=queue)
    with patch.object(hivemind_mic_sat, "HiveMessageBusClient") as bus, \
         patch.object(hivemind_mic_sat, "OVOSMicrophoneFactory"), \
         patch.object(hivemind_mic_sat, "OVOSVADFactory"), \
         patch.object(hivemind_mic_sat, "PlaybackThread", return_value=playback), \
         patch.dict("sys.modules", {"ovos_PHAL.service": None}):
        client = hivemind_mic_sat.HiveMindMicrophoneClient(enable_media=False)
    return client, bus.call_args.kwargs["bin_callbacks"], playback, queue


@pytest.mark.parametrize("suffix, extension", [
    (".ogg", ".ogg"), ("", ".wav"), (".not-an-extension", ".wav")])
def test_received_audio_is_stored_in_a_temporary_file_of_the_satellite(
        transforms, sent_name, suffix, extension):
    _, handler, _, queue = _satellite()

    handler.handle_receive_tts(b"binary audio", "hello", "en-US", sent_name + suffix)

    _check_stored(queue.get(timeout=5)[0], sent_name + suffix, b"binary audio", extension)


def _b64_answer():
    return Message("speak:b64_audio.response", {
        "audio": pybase64.b64encode(b"b64 audio").decode(),
        "utterance": "hello", "lang": "pt-PT"})


def test_b64_audio_is_stored_in_a_temporary_file_of_the_satellite(transforms, sent_name):
    client, _, _, queue = _satellite()

    client.handle_speak_b64(_b64_answer())

    _check_stored(queue.get(timeout=5)[0], sent_name, b"b64 audio", ".wav")


@pytest.mark.parametrize("transport", ["binary", "b64"])
def test_a_tts_transformer_runs_once_for_each_answer(transforms, sent_name, transport):
    client, handler, playback, queue = _satellite()

    if transport == "binary":
        handler.handle_receive_tts(b"binary audio", "hello", "pt-PT", sent_name + ".wav")
    else:
        client.handle_speak_b64(_b64_answer())
    _play(playback, queue)

    assert [lang for _, lang in transforms] == ["pt-PT"]


def test_a_played_file_is_deleted_and_a_queued_one_stays(transforms):
    client, _, playback, queue = _satellite()
    for _ in range(2):  # the same audio twice
        client.handle_speak_b64(_b64_answer())
    first, second = [item[0] for item in queue.queue]

    _play(playback, queue)

    assert not os.path.exists(first)
    assert os.path.isfile(second)


SATELLITE = '''
import time
from unittest.mock import patch

import hivemind_mic_sat as sat


def read_chunk():
    if not sat._audio_dir.cache_info().currsize:
        sat._store_audio(b"audio")
        print(sat._audio_dir().name, flush=True)
    time.sleep(0.05)


with patch.object(sat, "HiveMessageBusClient") as bus, \\
     patch.object(sat, "OVOSMicrophoneFactory") as mics, \\
     patch.object(sat, "OVOSVADFactory"), patch.object(sat, "NodeIdentity"):
    mics.create.return_value.read_chunk = read_chunk
    bus.return_value.close = lambda: print("closed", flush=True)
    sat.run.main(["--key", "k", "--password", "p", "--host", "ws://127.0.0.1",
                  "--port", "1", "--siteid", "test"])
'''


def test_sigterm_closes_the_client_and_removes_the_audio(tmp_path):
    satellite = subprocess.Popen(
        [sys.executable, "-c", SATELLITE], stdout=subprocess.PIPE, text=True,
        env={**os.environ, "TMPDIR": str(tmp_path)})
    try:
        for line in satellite.stdout:
            if line.startswith(str(tmp_path)):
                break
        audio_dir = line.strip()
        assert os.listdir(audio_dir)

        satellite.send_signal(signal.SIGTERM)
        output, _ = satellite.communicate(timeout=60)
    finally:
        satellite.kill()

    assert satellite.returncode == 0
    assert "closed" in output.splitlines()
    assert not os.path.exists(audio_dir)
