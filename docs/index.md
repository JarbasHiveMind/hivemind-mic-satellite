# hivemind-mic-satellite documentation

<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | xargs -n1 basename | sort) <(grep -o '([a-z0-9-]*\.md)' docs/index.md | tr -d '()' | sort -u)
see: ../README.md
-->

A device with a microphone and a speaker becomes a voice satellite of hivemind-core, with no speech models on the device.

The device runs voice activity detection only:

| Satellite | VAD | Wake word | STT | TTS |
| :--- | :--- | :--- | :--- | :--- |
| **hivemind-mic-satellite** | satellite | server | server | server |
| [HiveMind-voice-relay](https://github.com/JarbasHiveMind/HiveMind-voice-relay) | satellite | satellite | server | server |
| [HiveMind-voice-sat](https://github.com/JarbasHiveMind/HiveMind-voice-sat) | satellite | satellite | satellite | satellite |

"Satellite" means that the plugin runs in the satellite program. A plugin can call a remote service. The default STT and
TTS plugins of voice-sat call public OpenVoiceOS servers.

## Quickstart

```bash
uv pip install --prerelease=allow hivemind-mic-satellite ovos-microphone-plugin-alsa ovos-vad-plugin-silero
hivemind-client --app mic-satellite set-identity --key <access_key> --password <password> --host <server_address>
hivemind-mic-sat
```

The server part comes first. Read [Getting started](getting-started.md).

## Pages

| Page | What you get there |
| :--- | :--- |
| [Getting started](getting-started.md) | A local server, a client entry, the identity and the first connection |
| [Configuration](configuration.md) | Command options, identity file, microphone, VAD and optional plugins |
| [Architecture](architecture.md) | The listen loop, the messages and the audio playback |
| [Deployment](deployment.md) | A systemd service and Raspberry Pi notes |
| [Troubleshooting](troubleshooting.md) | Error messages and their repairs |
| [Testing](testing.md) | How to run the tests and what they replace |
