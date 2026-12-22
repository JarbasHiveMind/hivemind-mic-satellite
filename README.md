[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](pyproject.toml)
[![PyPI](https://img.shields.io/pypi/v/hivemind-mic-satellite)](https://pypi.org/project/hivemind-mic-satellite/)
[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/JarbasHiveMind/hivemind-mic-satellite)

# HiveMind Microphone Satellite

<!-- agent-hint
covers: what hivemind-mic-satellite is, how to install it and connect it to hivemind-core
source: hivemind_mic_sat/__init__.py, pyproject.toml
generated: no
verify: grep -q 'hivemind-client --app mic-satellite set-identity' README.md && grep -q 'app_name="mic-satellite"' hivemind_mic_sat/__init__.py
see: docs/index.md
-->

`hivemind-mic-satellite` turns a small device with a microphone and a speaker into a voice satellite of a
[HiveMind](https://github.com/JarbasHiveMind/HiveMind-core) server. The device runs voice activity detection (VAD) only.
It streams the speech to the server. The server detects the wake word, does speech-to-text (STT), runs the intent and
does text-to-speech (TTS). The device plays the answer.

| Satellite | VAD | Wake word | STT | TTS |
| :--- | :--- | :--- | :--- | :--- |
| **hivemind-mic-satellite** | satellite | server | server | server |
| [HiveMind-voice-relay](https://github.com/JarbasHiveMind/HiveMind-voice-relay) | satellite | satellite | server | server |
| [HiveMind-voice-sat](https://github.com/JarbasHiveMind/HiveMind-voice-sat) | satellite | satellite | satellite | satellite |

"Satellite" means that the plugin runs in the satellite program. A plugin can call a remote service. The default STT and
TTS plugins of voice-sat call public OpenVoiceOS servers.

## Install

Python 3.11 or later is necessary.

```bash
uv pip install --prerelease=allow hivemind-mic-satellite ovos-microphone-plugin-alsa ovos-vad-plugin-silero
```

## Quickstart

The server needs `hivemind-core` and
[hivemind-audio-binary-protocol](https://github.com/JarbasHiveMind/hivemind-audio-binary-protocol).
[Getting started](docs/getting-started.md) gives the full server setup.

On the server:

```bash
hivemind-core add-client --name my-mic-sat --allow recognizer_loop:utterance --allow speak:synth
hivemind-core listen
```

On the satellite, with the access key and password that `add-client` printed:

```bash
hivemind-client --app mic-satellite set-identity --key <access_key> --password <password> --host <server_address>
hivemind-mic-sat
```

```text
hivemind_mic_sat:__init__:102 - INFO - == connected to HiveMind
hivemind_mic_sat:run:196 - INFO - Listener Loop Started
```

## Documentation

| Page | Content |
| :--- | :--- |
| [Getting started](docs/getting-started.md) | From an empty machine to a connected satellite |
| [Configuration](docs/configuration.md) | Command options, identity file, plugins |
| [Architecture](docs/architecture.md) | What runs on the device and what goes over the network |
| [Deployment](docs/deployment.md) | systemd service and Raspberry Pi notes |
| [Troubleshooting](docs/troubleshooting.md) | Error messages and their repairs |
| [Testing](docs/testing.md) | The test suite |

## License

Apache-2.0 (`pyproject.toml`).
