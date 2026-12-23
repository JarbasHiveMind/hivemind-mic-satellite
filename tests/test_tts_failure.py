"""The server answers ``speak:b64_audio`` with a null ``audio`` when its TTS fails.

An empty ``audio`` is a failure too.
"""
from unittest.mock import MagicMock, patch

import pytest
from ovos_bus_client.message import Message

import hivemind_mic_sat as entry


@pytest.mark.parametrize("audio", [None, ""], ids=["null", "empty"])
def test_no_audio_is_logged_and_nothing_plays(audio):
    satellite = MagicMock()
    response = Message("speak:b64_audio.response",
                       {"utterance": "hello", "audio": audio, "listen": True})

    with patch.object(entry, "LOG") as log:
        entry.HiveMindMicrophoneClient.handle_speak_b64(satellite, response)

    satellite.playback.put.assert_not_called()
    assert "hello" in log.error.call_args.args[0]
