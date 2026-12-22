# Run the satellite as a service

<!-- agent-hint
covers: how to start hivemind-mic-sat at boot, and Raspberry Pi notes
source: hivemind_mic_sat/__init__.py:run, pyproject.toml
generated: no
verify: grep -q 'hivemind-mic-sat = "hivemind_mic_sat:run"' pyproject.toml && grep -q 'ExecStart=.*/hivemind-mic-sat' docs/deployment.md
see: troubleshooting.md
-->

This page starts the satellite at boot.

## systemd user service

Store the identity as the same user first. Create `~/.config/systemd/user/hivemind-mic-sat.service`. Change the path
to the virtual environment that holds the satellite.

```ini
[Unit]
Description=HiveMind microphone satellite
After=network-online.target sound.target

[Service]
ExecStart=%h/.venv/bin/hivemind-mic-sat
Restart=on-failure
RestartSec=10

[Install]
WantedBy=default.target
```

```bash
systemctl --user enable hivemind-mic-sat
systemctl --user start hivemind-mic-sat
loginctl enable-linger "$USER"
journalctl --user -u hivemind-mic-sat -f
```

`enable-linger` starts user services at boot.

## Raspberry Pi

A Raspberry Pi with a USB microphone and a speaker is sufficient. Raspberry Pi OS needs Python 3.11 or later.
A Pi Zero has no audio output. Use a USB audio adapter or an audio HAT.

`arecord -l` lists input devices and `aplay -l` lists output devices. To make card 1 the ALSA default, create
`/etc/asound.conf`:

```
defaults.pcm.card 1
defaults.ctl.card 1
```

The `ovos-vad-plugin-webrtcvad` plugin uses less CPU than Silero.

## Containers

The container must get the sound device (`--device /dev/snd`), the identity file and the build tools for
`pyalsaaudio`.

---
[← Architecture](architecture.md) · [Home](index.md) · [Next →](troubleshooting.md)
