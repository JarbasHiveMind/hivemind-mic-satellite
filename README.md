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
[HiveMind](https://github.com/JarbasHiveMind/HiveMind-core) server. The device needs no wake word, speech-to-text (STT)
or text-to-speech (TTS) engine. It uses voice activity detection (VAD) to find speech, and streams the speech to the
server. The server detects the wake word and does STT and TTS. An
[OpenVoiceOS](https://github.com/OpenVoiceOS/ovos-core) instance behind the server runs the intent. The device plays the
answer.

| Satellite | VAD | Wake word | STT | TTS |
| :--- | :--- | :--- | :--- | :--- |
| **hivemind-mic-satellite** | satellite | server | server | server |
| [HiveMind-voice-relay](https://github.com/JarbasHiveMind/HiveMind-voice-relay) | satellite | satellite | server | server |
| [HiveMind-voice-sat](https://github.com/JarbasHiveMind/HiveMind-voice-sat) | satellite | satellite | satellite | satellite |

"Satellite" means that the plugin runs in the satellite program. A plugin can call a remote service.

## Install

Python 3.11 or later is necessary. You need a prerelease, so keep `--prerelease=allow`.

```bash
uv pip install --prerelease=allow hivemind-mic-satellite ovos-microphone-plugin-alsa ovos-vad-plugin-silero
```

The ALSA plugin builds `pyalsaaudio` from source. On Debian and Raspberry Pi OS, install `build-essential`,
`python3-dev` and `libasound2-dev` first. To play sound, the device also needs a command line audio player, for example
`aplay` and `mpg123`.

## Quickstart

On the server, install `hivemind-core`, the
[audio binary protocol](https://github.com/JarbasHiveMind/hivemind-audio-binary-protocol) and the speech plugins:

```bash
uv pip install --prerelease=allow hivemind-core hivemind-audio-binary-protocol \
    ovos-stt-plugin-server ovos-tts-plugin-server ovos-vad-plugin-silero ovos-ww-plugin-precise-onnx
```

Put this block in `~/.config/hivemind-core/server.json`. Without it, the server does not process audio.

```json
{
  "binary_protocol": {"module": "hivemind-audio-binary-protocol-plugin"}
}
```

Add a client that may send the two message types of this satellite, and start the server:

```bash
hivemind-core add-client --name my-mic-sat --allow recognizer_loop:utterance --allow speak:synth
hivemind-core listen
```

Answers come from OpenVoiceOS. Run it on the server machine. On the satellite, use the access key and password that
`add-client` printed:

```bash
hivemind-client --app mic-satellite set-identity --key <access_key> --password <password> --host <server_address>
hivemind-mic-sat
```

The log shows `== connected to HiveMind` and then `Listener Loop Started`. Say "hey mycroft" and then a command.
[Getting started](docs/getting-started.md) gives each step.

## Documentation

| Page | Content |
| :--- | :--- |
| [Getting started](docs/getting-started.md) | From an empty machine to a connected satellite |
| [Configuration](docs/configuration.md) | Command options, identity file, plugins |
| [Architecture](docs/architecture.md) | What runs on the device and what goes over the network |
| [Deployment](docs/deployment.md) | systemd service and Raspberry Pi notes |
| [Troubleshooting](docs/troubleshooting.md) | Error messages and their repairs |
| [Testing](docs/testing.md) | The test suite |
| [HiveMind community docs](https://jarbashivemind.github.io/HiveMind-community-docs/satellites/mic-satellite/) | This satellite in the HiveMind documentation |

## License

Apache-2.0 (`pyproject.toml`).
