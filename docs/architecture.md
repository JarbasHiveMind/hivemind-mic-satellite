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
    participant O as OpenVoiceOS
    S->>H: RAW_AUDIO chunks (while there is speech)
    H->>H: wake word, STT
    H-->>S: recognizer_loop:utterance
    H->>O: recognizer_loop:utterance
    O-->>H: speak
    H-->>S: speak
    S->>H: speak:synth
    H->>H: TTS
    H-->>S: TTS_AUDIO
```

The audio functions of `hivemind-core` come from
[hivemind-audio-binary-protocol](https://github.com/JarbasHiveMind/hivemind-audio-binary-protocol).

## Listen loop

1. The microphone plugin reads a chunk.
2. The VAD plugin classifies the chunk as speech or silence.
3. The first speech chunk starts the stream. The satellite sends each chunk as a binary `RAW_AUDIO` message with its
   sample rate and sample width. The server accepts 16 kHz, 16-bit audio.
4. After about 3 seconds without speech, the stream stops. See [Silence limit](configuration.md#silence-limit).

When there is no link or no session, the satellite drops the chunk, logs one warning and continues. The client
connects again. When the server refuses the satellite permanently, the next send ends the program with an error.

The wake word is on the server. Thus all speech that the VAD detects goes to the server, not only commands. If only the
audio after a wake word must leave the device, use
[HiveMind-voice-relay](https://github.com/JarbasHiveMind/HiveMind-voice-relay).

The server selects the wake word, STT and TTS. It listens for one wake word. It has no continuous listening, hybrid
listening, sleep mode or recording mode. After a skill asks a question, say the wake word again before the reply.

## Messages from the server

The satellite acts on these messages:

| Message | Action |
| :--- | :--- |
| `recognizer_loop:wakeword`, `recognizer_loop:record_begin`, `recognizer_loop:record_end` | Log |
| `recognizer_loop:utterance` | Log the recognized text |
| `recognizer_loop:speech.recognition.unknown` | Log `STT ERROR` |
| `speak` | Send `speak:synth` to get the audio |
| Binary `TTS_AUDIO` | Play the audio |
| `speak:b64_audio.response` | Decode and play the audio. With empty audio, log an error. |
| `mycroft.audio.play_sound` | Play a sound file |
| `ovos.utterance.handled` | Log |
| `hive.policy.denied` | Log a warning, one time for each pair of type and code |

A `play_sound` address that starts with `snd/` resolves to the files in the package: `acknowledge.mp3`, `error.mp3`
and `start_listening.wav`. Another address must be a file path on the satellite. The server requests
`snd/start_listening.wav` when it detects the wake word.

## Playback

The satellite writes each received answer to a new temporary file and puts the file in the `ovos-audio` playback queue.
The playback thread applies the TTS transformers, plays the audio and then deletes the received file.

The files are in a `hivemind-audio-*` directory in the system temporary directory. Each process has its own directory,
and removes it at exit. On `SIGTERM`, the satellite stops, closes the connection and removes the directory. A process
that is killed with `SIGKILL` leaves the directory.

## Connection

The server permits message types for each client. The satellite sends `speak:synth`. The server handles the recognized
text as a `recognizer_loop:utterance` message from this client. The client entry must permit both.

`hivemind-bus-client` does the handshake, pins the server key at the first connection and connects again after a lost
connection.

---
[← Configuration](configuration.md) · [Home](index.md) · [Next →](deployment.md)
