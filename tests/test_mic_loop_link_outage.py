"""A link outage drops audio chunks and does not end the microphone loop."""
from unittest.mock import patch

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
    def __init__(self):
        self.sent = []

    def emit(self, message, binary_type=None):
        error = LINK[message.payload[0]]
        if error:
            raise error
        self.sent.append(message.payload)


def test_the_loop_sends_again_after_each_outage():
    client = HiveMindMicrophoneClient.__new__(HiveMindMicrophoneClient)
    client.mic = FakeMic(client)
    client.vad = SpeechVAD()
    client.playback = FakePlayback()
    client.audio_transformers = NoTransformers()
    client.hm_bus = OutageBus()

    with patch.object(hivemind_mic_sat.LOG, "warning") as warning:
        client.run()

    assert client.hm_bus.sent == [b"\x00", b"\x04", b"\x07"]
    assert warning.call_count == 2  # one for each outage
