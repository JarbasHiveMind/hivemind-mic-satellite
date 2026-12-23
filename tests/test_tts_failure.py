"""The server answers ``speak:b64_audio`` with a null ``audio`` when its TTS fails."""
from unittest.mock import MagicMock, patch

from ovos_bus_client.message import Message

import hivemind_mic_sat as entry


def test_a_null_audio_is_logged_and_nothing_plays():
    satellite = MagicMock()
    response = Message("speak:b64_audio.response",
                       {"utterance": "hello", "audio": None, "listen": True})

    with patch.object(entry, "LOG") as log:
        entry.HiveMindMicrophoneClient.handle_speak_b64(satellite, response)

    satellite.playback.put.assert_not_called()
    assert "hello" in log.error.call_args.args[0]
