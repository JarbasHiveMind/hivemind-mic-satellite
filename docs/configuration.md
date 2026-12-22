# Configure the satellite

<!-- agent-hint
covers: command options, the identity file and the plugins of hivemind-mic-satellite
source: hivemind_mic_sat/__init__.py
generated: no
verify: for o in key password host port siteid; do grep -q "\-\-$o" docs/configuration.md && grep -q "click.option(\"--$o\"" hivemind_mic_sat/__init__.py || exit 1; done
see: architecture.md
-->

This page lists the settings of the satellite.

## Command options

Each option is optional. Without it, `hivemind-mic-sat` reads the value from the identity file.

| Option | Default | Effect |
| :--- | :--- | :--- |
| `--key` | identity file | Access key |
| `--password` | identity file | Password |
| `--host` | identity file | Server address. `ws://` is added when you give no scheme. |
| `--port` | identity file, or 5678 | Server port |
| `--siteid` | identity file, or `unknown` | No effect. To set the site, use `set-identity --siteid`. |

```bash
hivemind-mic-sat --key <access_key> --password <password> --host 192.168.1.10 --port 5678
```

With a `wss://` address, the satellite accepts a self-signed certificate.

## Identity file

`hivemind-client --app mic-satellite set-identity` writes `~/.config/hivemind/mic-satellite/_identity.json`.
If that file does not exist, the satellite reads an existing shared file, `~/.config/hivemind/_identity.json`.

## OpenVoiceOS configuration

The satellite reads `~/.config/mycroft/mycroft.conf`. Without this file, the OpenVoiceOS defaults apply: the ALSA
microphone plugin and the Silero VAD plugin.

```json
{
  "microphone": {
    "module": "ovos-microphone-plugin-alsa",
    "ovos-microphone-plugin-alsa": {"device": "default"}
  },
  "VAD": {"module": "ovos-vad-plugin-silero"}
}
```

`arecord -l` lists the ALSA input devices. For card 1, device 0, set `"device": "hw:1,0"`.

Other microphone plugins are
[ovos-microphone-plugin-pyaudio](https://github.com/OpenVoiceOS/ovos-microphone-plugin-pyaudio) and
[ovos-microphone-plugin-sounddevice](https://github.com/OpenVoiceOS/ovos-microphone-plugin-sounddevice).
Another VAD plugin is [ovos-vad-plugin-webrtcvad](https://github.com/OpenVoiceOS/ovos-vad-plugin-webrtcvad).

## Silence limit

The satellite stops the audio stream after 6 seconds without speech. The value is fixed in
`hivemind_mic_sat/__init__.py` (`max_silence_duration`).

## Optional plugins

| Plugin type | Effect | How to enable it |
| :--- | :--- | :--- |
| PHAL | Hardware such as LEDs and buttons | Install `ovos-PHAL` |
| Audio transformers | Change each microphone chunk before it goes to the server | Name the plugin in `audio_transformers` |
| TTS transformers | Change the answer audio before playback | Name the plugin in `tts_transformers` |
| G2P | Visemes for mouth movement | Set `g2p.module` |
| Media playback | Play media that a skill requests | Install an ovos-audio backend plugin |

A transformer plugin runs only when `mycroft.conf` names it:

```json
{
  "tts_transformers": {
    "ovos-tts-transformer-sox-plugin": {"pitch": 300}
  }
}
```

The server can run transformers too. Enable each plugin on one side only. If both sides run it, the effect occurs two
times. A dialog transformer on the server changes the text before TTS.

## TTS transport

`hivemind-mic-sat` asks for binary audio (`speak:synth`). A program that builds `HiveMindMicrophoneClient` with
`prefer_b64=True` asks for base64 audio (`speak:b64_audio`). Then the client entry on the server must permit
`speak:b64_audio`.

---
[← Getting started](getting-started.md) · [Home](index.md) · [Next →](architecture.md)
