# How the satellite works

<!-- agent-hint
covers: the listen loop, the messages on the wire and the playback path
source: hivemind_mic_sat/__init__.py
generated: no
verify: grep -q 'RAW_AUDIO' docs/architecture.md && grep -q 'HiveMindBinaryPayloadType.RAW_AUDIO' hivemind_mic_sat/__init__.py
see: deployment.md
-->

This page tells what runs on the device and what goes between the device and the server.

```mermaid
sequenceDiagram
    participant S as Satellite
    participant H as hivemind-core
    S->>H: RAW_AUDIO chunks (while there is speech)
    H->>H: wake word, STT, intent
    H-->>S: recognizer_loop:utterance, speak
    S->>H: speak:synth
    H->>H: TTS
    H-->>S: TTS_AUDIO
```

## Listen loop

1. The microphone plugin reads a chunk.
2. The VAD plugin classifies the chunk as speech or silence.
3. The first speech chunk starts the stream. The satellite sends each chunk as a binary `RAW_AUDIO` message with its
   sample rate and sample width. The server accepts 16 kHz, 16-bit audio.
4. After 6 seconds without speech, the stream stops.

The wake word is on the server. Thus all speech that the VAD detects goes to the server, not only commands. If only the
audio after a wake word must leave the device, use
[HiveMind-voice-relay](https://github.com/JarbasHiveMind/HiveMind-voice-relay).

The server selects the wake word, STT and TTS. It listens for one wake word. It has no continuous listening, hybrid
listening, sleep mode or recording mode.

## Messages from the server

The satellite acts on these message types:

| Type | Action |
| :--- | :--- |
| `recognizer_loop:wakeword`, `record_begin`, `record_end` | Log |
| `recognizer_loop:utterance` | Log the recognized text |
| `recognizer_loop:speech.recognition.unknown` | Log an STT error |
| `speak` | Send `speak:synth` to get the audio |
| `speak:b64_audio.response` | Decode and play the audio |
| `mycroft.audio.play_sound` | Play a sound file |
| `ovos.utterance.handled` | Log |

A `play_sound` address that starts with `snd/` resolves to the files in the package: `acknowledge.mp3`, `error.mp3`
and `start_listening.wav`. Another address must be a file path on the satellite.

## Playback

The satellite writes the received audio to `/tmp/`, applies the TTS transformers and puts the file in the
`ovos-audio` playback queue.

## Connection

The server permits message types for each client. The satellite sends `speak:synth`, and the server sends the
recognized text to the agent as `recognizer_loop:utterance` from this client. The client entry must permit both.

`hivemind-bus-client` does the handshake, pins the server key at the first connection and connects again after a lost
connection.

---
[← Configuration](configuration.md) · [Home](index.md) · [Next →](deployment.md)
