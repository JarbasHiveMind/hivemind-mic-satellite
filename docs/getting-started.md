# Get a satellite connected

<!-- agent-hint
covers: the path from an empty machine to a satellite connected to a local hivemind-core
source: hivemind_mic_sat/__init__.py:run, pyproject.toml
generated: no
verify: grep -q 'allow recognizer_loop:utterance --allow speak:synth' docs/getting-started.md && grep -q '"speak:synth"' hivemind_mic_sat/__init__.py && grep -q 'app_name="mic-satellite"' hivemind_mic_sat/__init__.py
see: configuration.md
-->

This page starts a server, adds a client for the satellite, stores the identity on the satellite and connects.
The server and the satellite can be the same machine. In that case, use `127.0.0.1` as the server address.
Both need Python 3.11 or later.

## 1. Install the server

```bash
uv venv && source .venv/bin/activate
uv pip install --prerelease=allow hivemind-core hivemind-audio-binary-protocol \
    ovos-stt-plugin-server ovos-tts-plugin-server ovos-vad-plugin-silero ovos-ww-plugin-precise-onnx
```

Tell `hivemind-core` to process audio. Put this block in `~/.config/hivemind-core/server.json`. If the file does not
exist, create it with this content. `hivemind-core` adds the other settings at the first start.

```json
{
  "binary_protocol": {"module": "hivemind-audio-binary-protocol-plugin"}
}
```

With no other settings, the server reads the STT, TTS, VAD and wake word from `mycroft.conf`. The OpenVoiceOS defaults
are the public OpenVoiceOS STT and TTS servers and the wake word "hey mycroft".

`hivemind-core` sends the recognized text to an OpenVoiceOS message bus at `127.0.0.1:8181`. To get answers, run
[OpenVoiceOS](https://github.com/OpenVoiceOS/ovos-core) with its skills on the server machine. The satellite connects
without it.

## 2. Add a client

A new client may send nothing until you permit message types. This satellite needs two.

```bash
hivemind-core add-client --name my-mic-sat --allow recognizer_loop:utterance --allow speak:synth
```

```text
Database backend: SQLiteDB
Credentials added to database!

Node ID: 1
Admin Privileges: False
Friendly Name: my-mic-sat
Access Key: <access_key>
Password: <password>
Allowed Message Types: recognizer_loop:utterance, speak:synth
```

## 3. Start the server

```bash
hivemind-core listen
```

The server listens on port 5678. The log ends with `ws listener started`.

## 4. Install the satellite

```bash
uv venv && source .venv/bin/activate
uv pip install --prerelease=allow hivemind-mic-satellite ovos-microphone-plugin-alsa ovos-vad-plugin-silero
```

The ALSA plugin builds `pyalsaaudio` from source. On Debian and Raspberry Pi OS, install `build-essential` and
`libasound2-dev` first.

## 5. Store the identity

Use the app name `mic-satellite`. `hivemind-mic-sat` reads the identity of that name.

```bash
hivemind-client --app mic-satellite set-identity \
  --key <access_key> --password <password> --host <server_address>
```

```text
PUBKEY: -----BEGIN PUBLIC KEY-----
...
-----END PUBLIC KEY-----
identity saved: /home/<user>/.config/hivemind/mic-satellite/_identity.json
```

To examine the connection, run `hivemind-client --app mic-satellite test-identity`:

```text
== Identity successfully connected to HiveMind!
```

## 6. Run

```bash
hivemind-mic-sat
```

```text
hivemind_mic_sat:__init__:102 - INFO - == connected to HiveMind
ovos_audio.audio:find_default:113 - ERROR - No audio player plugins found!
hivemind_mic_sat:__init__:128 - WARNING - PHAL is not available
hivemind_mic_sat:run:196 - INFO - Listener Loop Started
```

The `ERROR` and `WARNING` lines are about optional plugins for media playback and hardware. The satellite works without
them.

Say "hey mycroft" and then a command. When the VAD detects speech, the log shows `Speech start, initiating audio
transmission`. When the server recognizes the command, the log shows `UTTERANCE:` and then `SPEAK:` with the answer.

---
[Home](index.md) · [Next →](configuration.md)
