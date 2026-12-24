# Configure the satellite

<!-- agent-hint
covers: command options, the identity file and the plugins of hivemind-mic-satellite
source: hivemind_mic_sat/__init__.py, pyproject.toml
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
| `--siteid` | identity file, or `unknown` | Site of this connection. The satellite reports it to the server. |

```bash
hivemind-mic-sat --key <access_key> --password <password> --host 192.168.1.10 --port 5678
```

With a `wss://` address, the satellite does not examine the TLS certificate of the server.

## Identity file

`hivemind-client --app mic-satellite set-identity` writes `~/.config/hivemind/mic-satellite/_identity.json`.
If that file does not exist, the satellite reads an existing shared file, `~/.config/hivemind/_identity.json`.

## OpenVoiceOS configuration

The satellite reads the OpenVoiceOS configuration. Put your settings in `~/.config/mycroft/mycroft.conf`. Without
your settings, the OpenVoiceOS defaults apply: the ALSA microphone plugin and the Silero VAD plugin.

The microphone and VAD settings are in the `listener` section:

```json
{
  "listener": {
    "microphone": {
      "module": "ovos-microphone-plugin-alsa",
      "ovos-microphone-plugin-alsa": {"device": "default"}
    },
    "VAD": {"module": "ovos-vad-plugin-silero"}
  }
}
```

`arecord -l` lists the ALSA input devices. For card 1, device 0, set `"device": "plughw:1,0"`.
The `plughw` device converts the sample rate when the card needs it.

Other microphone plugins are
[ovos-microphone-plugin-pyaudio](https://github.com/OpenVoiceOS/ovos-microphone-plugin-pyaudio) and
[ovos-microphone-plugin-sounddevice](https://github.com/OpenVoiceOS/ovos-microphone-plugin-sounddevice).
Another VAD plugin is [ovos-vad-plugin-webrtcvad](https://github.com/OpenVoiceOS/ovos-vad-plugin-webrtcvad).

## Language

`lang` is a top-level key of `mycroft.conf`:

```json
{
  "lang": "pt-PT"
}
```

It is the language of the session that the satellite declares to the server. The satellite sends no language with the
microphone audio. The server transcribes the audio in the language of its own STT plugin. Thus set the STT language on
the server.

## Audio playback

The satellite plays audio with a command line program. It uses the first one that it finds for the file type: sox
`play`, `ogg123` (OGG), `pw-play`, `paplay` or `aplay` (WAV), or `mpg123`. To select the program, set
`play_wav_cmdline`, `play_mp3_cmdline` or `play_ogg_cmdline` in `mycroft.conf`. `%1` stands for the file:

```json
{
  "play_wav_cmdline": "aplay -D plughw:1,0 %1"
}
```

## Silence limit

The satellite stops the audio stream after about 3 seconds without speech. The limit is fixed in
`hivemind_mic_sat/__init__.py`. `max_silence_duration` is 6, but the loop counts each chunk of 16-bit mono audio as two
times its real length. The log line `No speech for 6 seconds, stopping audio transmission` shows the counted value.

## Optional plugins

| Plugin type | Effect | How to enable it |
| :--- | :--- | :--- |
| PHAL | Hardware such as LEDs and buttons | Install `ovos-PHAL` and the PHAL plugin of your hardware |
| Audio transformers | Change each microphone chunk before it goes to the server | Install the plugin and name it in `audio_transformers` |
| TTS transformers | Change the answer audio before playback | Install the plugin and name it in `tts_transformers` |
| Media playback | Play media that a skill requests | Install an ovos-audio backend plugin |

`ovos-PHAL` only loads PHAL plugins. It controls no hardware without them. Install it with `--prerelease=allow`.
Version 0.2.12 of `ovos-PHAL` requires an `ovos-bus-client` older than 2.0.0, and the satellite does not accept that:

```bash
uv pip install --prerelease=allow ovos-PHAL <phal_plugin_package>
```

A transformer plugin runs only when `mycroft.conf` names it. `audio_transformers` and `tts_transformers` are top-level
keys:

```json
{
  "tts_transformers": {
    "<plugin name>": {}
  }
}
```

The satellite runs a TTS transformer two times on each answer. The satellite code runs it when the audio arrives, and
the `ovos-audio` playback thread runs it again.

The server can run TTS transformers too. Enable each TTS transformer on one side only. A dialog transformer on the
server changes the text before TTS. The server does not run audio transformers on the microphone stream of this
satellite.

## TTS transport

`hivemind-mic-sat` asks for binary audio (`speak:synth`). A program that builds `HiveMindMicrophoneClient` with
`prefer_b64=True` asks for base64 audio (`speak:b64_audio`). Then the client entry on the server must permit
`speak:b64_audio`.

---
[← Getting started](getting-started.md) · [Home](index.md) · [Next →](architecture.md)
