# Troubleshooting

<!-- agent-hint
covers: the error messages of a satellite that does not connect or does not answer
source: hivemind_mic_sat/__init__.py, hivemind-bus-client
generated: no
verify: grep -q 'NodeIdentity not set' docs/troubleshooting.md && grep -q 'NodeIdentity not set' hivemind_mic_sat/__init__.py
see: testing.md
-->

Find the message that you see.

## `RuntimeError: NodeIdentity not set`

The satellite has no access key, password or server address. Run
`hivemind-client --app mic-satellite set-identity`, or give `--key`, `--password` and `--host`.

## `protocol v3 Noise handshake FAILED (wrong password or tampered negotiation)`

The password is not the password of this client on the server. The satellite tries again and does not stop.
Store the correct password with `set-identity`. After 5 failures in 60 seconds, the server refuses more attempts from
that access key until the period ends.

## `client Noise static key contradicts the pinned key`

The server pins the key of the first device that uses an access key. A different device, or a device with a new home
directory, gets this message. Add a new client for it, or clear the pin on the server:

```bash
hivemind-core reset-noise-pin <node_id>
```

## The server key changed

The satellite pins the server key at the first connection. After a new installation of the server, run:

```bash
hivemind-client --app mic-satellite forget-server
```

## No connection

1. Make sure that `hivemind-core listen` runs and that port 5678 is open: `nc -z <server_address> 5678`.
2. Make sure that the client is in `hivemind-core list-clients`.

## `hive.policy.denied`

The client entry does not permit a message type that the satellite needs. With no `speak:synth`, there is no answer
audio. The server log shows:

```text
policy denied 'speak:synth' from HiveMessageBusClientV0.0.1::1::my-mic-sat::...: acl_disallowed_type (speak:synth not in allowed_types)
```

Permit both types. The number is the node ID from `hivemind-core list-clients`.

```bash
hivemind-core allow-msg recognizer_loop:utterance speak:synth 1
```

## `Speech start` in the log, but no `UTTERANCE`

1. Make sure that `server.json` has the `binary_protocol` block of [Getting started](getting-started.md).
   The server log must show `BinaryData protocol: AudioBinaryProtocol`.
2. Say the wake word of the server before the command.
3. Make sure that the client entry permits `recognizer_loop:utterance`.

## No `Speech start` in the log

The VAD detects no speech. Examine the microphone and its level (`alsamixer`):

```bash
arecord -D hw:1,0 -f S16_LE -r 16000 -d 3 test.wav && aplay test.wav
```

The user that runs the satellite must have access to the sound devices, usually through the `audio` group.

## `SPEAK:` in the log, but no sound

1. `Received TTS: <file>` means that the audio arrived. Examine the output device with `speaker-test -t wav -c 2`.
2. Without that line, examine the server log for TTS errors.

## More log detail

Set `"log_level": "DEBUG"` in `mycroft.conf`.

---
[← Deployment](deployment.md) · [Home](index.md) · [Next →](testing.md)
