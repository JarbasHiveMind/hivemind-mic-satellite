# Get a satellite connected

<!-- agent-hint
covers: the path from an empty machine to a satellite connected to a local hivemind-core
source: hivemind_mic_sat/__init__.py:run, pyproject.toml
generated: no
verify: grep -q 'allow recognizer_loop:utterance --allow speak:synth' docs/getting-started.md && grep -q '"speak:synth"' hivemind_mic_sat/__init__.py && grep -q 'app_name="mic-satellite"' hivemind_mic_sat/__init__.py
see: configuration.md
-->

This page starts a server, adds a client for the satellite, stores the identity on the satellite and connects.
The server and the satellite both need Python 3.11 or later. They can be the same machine. In that case, use
`127.0.0.1` as the server address. Use one folder and one terminal for steps 1 to 3, and a second folder and terminal
for steps 4 to 6. Each folder gets its own `.venv`.

## 1. Install the server

```bash
uv venv && source .venv/bin/activate
uv pip install --prerelease=allow hivemind-core hivemind-audio-binary-protocol \
    ovos-stt-plugin-server ovos-tts-plugin-server ovos-vad-plugin-silero ovos-ww-plugin-precise-onnx
```

Tell `hivemind-core` to process audio. Put this block in `~/.config/hivemind-core/server.json`. If the file does not
exist, create it with this content. `hivemind-core` uses its defaults for the settings that the file does not hold.

```json
{
  "binary_protocol": {"module": "hivemind-audio-binary-protocol-plugin"}
}
```

With this block only, the server reads the STT, TTS, VAD and wake word settings from `mycroft.conf`. The OpenVoiceOS
defaults are public STT and TTS servers and the wake word "hey mycroft". With these defaults, the speech and the answer
text leave your network.

`hivemind-core` sends the recognized text to an OpenVoiceOS message bus at `127.0.0.1:8181`. To get answers, run
[OpenVoiceOS](https://github.com/OpenVoiceOS/ovos-core) with its skills on the server machine. Without it, the
satellite connects but gets no answer.

## 2. Add a client

A new client may send nothing until you permit message types. This satellite needs two.

```bash
hivemind-core add-client --name my-mic-sat --allow recognizer_loop:utterance --allow speak:synth
```

The command prints the node ID, the access key, the password and the allowed message types. Keep the access key and the
password for step 5.

## 3. Start the server

```bash
hivemind-core listen
```

The server listens on port 5678. The log shows `ws listener started`.

## 4. Install the satellite

```bash
uv venv && source .venv/bin/activate
uv pip install --prerelease=allow hivemind-mic-satellite ovos-microphone-plugin-alsa ovos-vad-plugin-silero
```

The ALSA plugin builds `pyalsaaudio` from source. On Debian and Raspberry Pi OS, install `build-essential`,
`python3-dev` and `libasound2-dev` first. To play sound, install a command line audio player, for example the
`alsa-utils` (`aplay`) and `mpg123` packages.

## 5. Store the identity

Use the app name `mic-satellite`. `hivemind-mic-sat` reads the identity of that name.

```bash
hivemind-client --app mic-satellite set-identity \
  --key <access_key> --password <password> --host <server_address>
```

The command prints `identity saved:` and the path of the identity file.

To examine the connection, run `hivemind-client --app mic-satellite test-identity`. A good connection prints:

```text
== Identity successfully connected to HiveMind!
```

## 6. Run

```bash
hivemind-mic-sat
```

The log shows `== connected to HiveMind` and then `Listener Loop Started`. Without `ovos-PHAL` or a media backend
plugin, the log also has a warning or an error about them. The voice functions do not need these optional plugins.

Say "hey mycroft". The satellite plays a sound. Then say a command. When the VAD detects speech, the log shows
`Speech start, initiating audio transmission`. When the server recognizes the command, the log shows `UTTERANCE:`. When
OpenVoiceOS answers, the log shows `SPEAK:` with the answer.

---
[Home](index.md) · [Next →](configuration.md)
