# Troubleshooting

<!-- agent-hint
covers: the error messages of a satellite that does not connect or does not answer
source: hivemind_mic_sat/__init__.py, hivemind-bus-client, hivemind-core
generated: no
verify: grep -q 'NodeIdentity not set' docs/troubleshooting.md && grep -q 'NodeIdentity not set' hivemind_mic_sat/__init__.py
see: testing.md
-->

Find the message that you see.

## `RuntimeError: NodeIdentity not set`

The satellite has no access key, password or server address. Run
`hivemind-client --app mic-satellite set-identity`, or give `--key`, `--password` and `--host`.

## `HiveMind refused this identity: invalid api key`

The server does not know the access key. The satellite stops. Compare the key with `hivemind-core list-clients` on the
server, and store the correct one with `set-identity`.

## `protocol v3 Noise handshake FAILED (wrong password or tampered negotiation)`

The password is not the password of this client on the server. The satellite tries again. With the default server
settings, the server refuses an access key after 5 failed handshakes in 60 seconds. Then the satellite logs
`HiveMind refused this identity: too many failed handshakes` and stops. Store the correct password with
`set-identity`, wait 60 seconds and start the satellite.

## `client Noise static key contradicts the pinned key`

This message is in the server log. The server pins the key of the first device that uses an access key. A different
device, or a device with a new home directory, gets this message.

The satellite log shows the same text in the warning `HiveMind closed an established session with 1008`. The satellite
tries again, and the server refuses it again. Each refusal is a failed handshake. With the default server settings,
the server refuses the access key after 5 failed handshakes in 60 seconds. Then the satellite logs
`HiveMind refused this identity: too many failed handshakes` and does not connect again. In this case, the password is
not the cause.

Add a new client for the device, or clear the pin on the server:

```bash
hivemind-core reset-noise-pin <node_id>
```

Then wait 60 seconds and start the satellite again.

## `server Noise static key CHANGED`

The satellite pins the server key at the first connection, and the server shows a different key. The satellite
stops. If you did not install the server again, find the machine that answers at this address. If you did, run:

```bash
hivemind-client --app mic-satellite forget-server
```

## No connection

The log shows `HiveMind websocket connection refused` or `Can't start handshake because websocket connection is not yet
open...`. The satellite waits and tries again. Make sure that `hivemind-core listen` runs and that the port is open:
`nc -z <server_address> 5678`.

## `audio is not sent until the link is back`

The link to the server is down. The satellite drops the audio and connects again. Examine the server and the network.

## `policy denied` or `hivemind-core denied`

The satellite log shows the warning `hivemind-core denied '<type>' (code=<code>)` with the reason from the server. The
satellite logs each pair of type and code one time until you start it again. Thus examine the start of the log.

With `code=backend_unavailable`, the server cannot reach its OpenVoiceOS message bus. Start OpenVoiceOS on the server.

With `code=acl_disallowed_type`, the client entry does not permit a message type that the satellite needs. The warning
also names the `allow-msg` command.

The server log shows each message that the client entry does not permit:

```text
policy denied 'speak:synth' from <peer>: acl_disallowed_type (speak:synth not in allowed_types)
```

A client with no permitted type gets `policy denied binary payload`. Permit both types. The number is the node ID from
`hivemind-core list-clients`. A restart is not necessary.

```bash
hivemind-core allow-msg recognizer_loop:utterance speak:synth 1
```

## `Speech start` in the log, but no `UTTERANCE`

1. Make sure that `server.json` has the `binary_protocol` block of [Getting started](getting-started.md).
   The server log must show `BinaryData protocol: AudioBinaryProtocol`.
2. Say the wake word of the server before the command.
3. `STT ERROR` in the satellite log means that the server got no text from the audio. Examine the server log.

## `UTTERANCE` in the log, but no `SPEAK`

1. Make sure that OpenVoiceOS runs on the server. When it does not run, the server log shows `the agent bus is
   unreachable`.
2. Make sure that the client entry permits `recognizer_loop:utterance`.
3. Make sure that a skill answers the command.

## No `Speech start` in the log

The VAD detects no speech. Examine the microphone and its level (`alsamixer`):

```bash
arecord -D plughw:1,0 -f S16_LE -r 16000 -d 3 test.wav && aplay test.wav
```

The user that runs the satellite must have access to the sound devices, usually through the `audio` group.

## `SPEAK:` in the log, but no sound

1. `Received TTS: <file>` means that the audio arrived. Examine the output device with `speaker-test -t wav -c 2`.
2. `Failed to play` or `Can't find player for` means that there is no audio player. Refer to
   [Audio playback](configuration.md#audio-playback).
3. Without the `Received TTS` line, examine the server log for `TTS failed for` and for `policy denied`.
4. The satellite writes the audio to a file in the system temporary directory. Make sure that this directory is writable
   and has free space. The `TMPDIR` environment variable selects a different directory.

## More log detail

Set the environment variable `OVOS_DEFAULT_LOG_LEVEL`:

```bash
OVOS_DEFAULT_LOG_LEVEL=DEBUG hivemind-mic-sat
```

---
[← Deployment](deployment.md) · [Home](index.md) · [Next →](testing.md)
