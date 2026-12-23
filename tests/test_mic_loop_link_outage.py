"""A link outage drops audio chunks and does not end the microphone loop."""
from threading import Event
from unittest.mock import patch

import pytest
from hivemind_bus_client.exceptions import HandshakeNotComplete

import hivemind_mic_sat
from hivemind_mic_sat import HiveMindMicrophoneClient

# one entry for each chunk: what emit() raises for it, None when it is sent
LINK = [None,
        HandshakeNotComplete("handshake takes too long"),
        RuntimeError("websocket is not open"),
        ValueError("run_forever() has not started"),
        None,
        RuntimeError("websocket is not open"),
        RuntimeError("websocket is not open"),
        None]


class FakeMic:
    sample_rate = 16000
    sample_width = 2
    chunk_size = 4096

    def __init__(self, client):
        self._client = client
        self._chunks = [bytes([n]) for n in range(len(LINK))]

    def start(self):
        pass

    def read_chunk(self):
        if self._chunks:
            return self._chunks.pop(0)
        self._client.running = False
        return None


class SpeechVAD:
    def is_silence(self, chunk):
        return False


class FakePlayback:
    def start(self):
        pass


class NoTransformers:
    plugins = []


class OutageBus:
    stopping = False

    def __init__(self):
        self.sent = []
        self.handshake_event = Event()
        self.handshake_event.set()

    def emit(self, message, binary_type=None):
        error = LINK[message.payload[0]]
        if error:
            raise error
        self.sent.append(message.payload)


def satellite(bus, mic=FakeMic):
    client = HiveMindMicrophoneClient.__new__(HiveMindMicrophoneClient)
    client.mic = mic(client)
    client.vad = SpeechVAD()
    client.playback = FakePlayback()
    client.audio_transformers = NoTransformers()
    client.hm_bus = bus
    return client


def test_the_loop_sends_again_after_each_outage():
    client = satellite(OutageBus())

    with patch.object(hivemind_mic_sat.LOG, "warning") as warning:
        client.run()

    assert client.hm_bus.sent == [b"\x00", b"\x04", b"\x07"]
    assert warning.call_count == 2  # one for each outage


def test_a_refused_client_ends_the_loop():
    bus = OutageBus()
    # the server refused the client for good: no session, and no reconnect
    bus.handshake_event.clear()
    bus.stopping = True

    with pytest.raises(HandshakeNotComplete):
        satellite(bus).run()


def test_a_stop_during_an_outage_returns():
    bus = OutageBus()
    bus.handshake_event.clear()

    satellite(bus).run()  # FakeMic stops the client after the last chunk

    assert bus.sent == []


# time in chunks: chunk n is recorded at tick n
STALL_FROM, BACK, END = 3, 480, 485
BLOCK = 80  # emit() waits 10 s for a handshake


class QueueingMic(FakeMic):
    """Like the ALSA plugin: it records into a queue with no limit."""

    def __init__(self, client):
        super().__init__(client)
        self.now = self.next = 0

    def read_chunk(self):
        n, self.next = self.next, self.next + 1
        if n == END:
            self._client.running = False
            return None
        self.now = max(self.now, n)
        return n.to_bytes(2, "big")


class StalledHandshake:
    """The socket is open and the handshake is not complete for a minute."""
    stopping = False

    def __init__(self):
        self.sent = []
        self.handshake_event = self
        self.mic = None

    def is_set(self):
        return not STALL_FROM <= self.mic.now < BACK

    def emit(self, message, binary_type=None):
        if not self.is_set():
            self.mic.now += BLOCK
            raise HandshakeNotComplete("handshake takes too long")
        self.sent.append(int.from_bytes(message.payload, "big"))


def test_no_old_audio_goes_out_after_a_stalled_handshake():
    bus = StalledHandshake()
    client = satellite(bus, QueueingMic)
    bus.mic = client.mic

    client.run()

    assert bus.sent == [*range(STALL_FROM), *range(BACK, END)]


class BrokenPipeBus(OutageBus):
    """The socket drops under one send, before the event is cleared."""

    def emit(self, message, binary_type=None):
        if message.payload[0] == 1:
            raise BrokenPipeError(32, "Broken pipe")
        self.sent.append(message.payload)


def test_a_broken_pipe_during_a_send_drops_that_chunk_only():
    client = satellite(BrokenPipeBus())

    client.run()

    assert client.hm_bus.sent == [bytes([n]) for n in (0, 2, 3, 4, 5, 6, 7)]
