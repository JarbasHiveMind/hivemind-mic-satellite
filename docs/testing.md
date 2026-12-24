# Run the tests

<!-- agent-hint
covers: how to run the tests and what they replace
source: tests/, pyproject.toml
generated: no
verify: test -f tests/e2e/test_satellite_hivemind_e2e.py && test -f tests/e2e/test_acl.py && test -f tests/e2e/test_bridge1_conformance.py
see: index.md
-->

This page is for contributors.

```bash
uv venv && source .venv/bin/activate
uv pip install --prerelease=allow -e '.[e2e]'
pytest tests/
```

| Path | What it examines |
| :--- | :--- |
| `tests/test_identity_app_name.py` | The identity name and the error hint |
| `tests/test_raw_audio_metadata.py` | The sample rate and width on each audio frame |
| `tests/test_mic_loop_link_outage.py` | A lost link drops audio and does not end the microphone loop |
| `tests/test_tts_failure.py` | An empty base64 answer logs an error and plays nothing |
| `tests/test_received_audio.py` | The temporary audio files, one TTS transformer run for each answer and the `SIGTERM` stop |
| `tests/e2e/test_policy_denied.py` | A refusal by a real `hivemind-core` goes to the satellite log one time |
| `tests/e2e/test_satellite_hivemind_e2e.py` | The satellite code against a real `hivemind-core` over a local WebSocket |
| `tests/e2e/test_siteid.py` | The site that the command reports to the server |
| `tests/e2e/test_bridge1_conformance.py` | Envelope, source, destination, session and order rules |
| `tests/e2e/test_acl.py` | Message type permissions, skill blacklist and reserved session |

The end-to-end tests use [hivescope](https://github.com/JarbasHiveMind/hivescope). The tests of the satellite code
replace the microphone and the VAD with test objects and start no audio device. CI runs `tests/` on Python 3.11 to 3.13
(`.github/workflows/build_tests.yml`).

---
[← Troubleshooting](troubleshooting.md) · [Home](index.md)
