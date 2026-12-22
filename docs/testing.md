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
| `tests/e2e/test_satellite_hivemind_e2e.py` | The satellite code against a real `hivemind-core` over a local WebSocket |
| `tests/e2e/test_bridge1_conformance.py` | Envelope, source, destination, session and order rules |
| `tests/e2e/test_acl.py` | Message type permissions, skill blacklist and reserved session |

The end-to-end tests use [hivescope](https://github.com/JarbasHiveMind/hivescope). They replace the microphone and the
VAD with test objects and start no audio device. CI runs `tests/` on Python 3.11 to 3.13
(`.github/workflows/build_tests.yml`).

---
[← Troubleshooting](troubleshooting.md) · [Home](index.md)
