# AGENTS.md: hivemind-mic-satellite

## Purpose

A voice satellite with a microphone plugin and a VAD plugin, and no wake word, STT or TTS engine. It streams speech to
`hivemind-core` and plays the answer audio. The server does wake word, STT and TTS, and the agent behind it does intent.

## Map

| Path | Content |
| :--- | :--- |
| `hivemind_mic_sat/__init__.py` | The whole satellite and the `hivemind-mic-sat` command |
| `hivemind_mic_sat/res/snd/` | Bundled sounds |
| `tests/`, `tests/e2e/` | Unit tests and end-to-end tests with a real `hivemind-core` |
| `docs/` | User and contributor pages, start at `docs/index.md` |

## Set up and test

```bash
uv venv && source .venv/bin/activate
uv pip install --prerelease=allow -e '.[e2e]'
pytest tests/
```

## Rules

- The identity name is `mic-satellite` (`tests/test_identity_app_name.py`).
- Do not add wake word, STT, TTS or intent processing to the satellite.
- The wire protocol, key pinning and reconnection belong to `hivemind-bus-client`.
- Missing credentials raise `RuntimeError` at start.
- A lost link drops audio chunks and does not end the loop (`tests/test_mic_loop_link_outage.py`).
- Every audio frame carries its sample rate and sample width (`tests/test_raw_audio_metadata.py`).
- Set the lowest version of each OVOS and HiveMind dependency in `pyproject.toml`, and keep the major version caps that
  are there. All metadata is in that file. No lockfile, no install from git.
- Do not edit `version.py` or `CHANGELOG.md`.
- Branch from `dev` and open a draft PR into `dev`.
