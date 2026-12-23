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

When the server refuses the satellite, the program ends with an error. `Restart=on-failure` starts it again.

## Raspberry Pi

Use a Raspberry Pi with a 64-bit operating system, a USB microphone and a speaker. `ovos-vad-plugin-silero` needs
`onnxruntime`, and PyPI has no `onnxruntime` package for 32-bit ARM. Thus the install commands of this documentation
fail on a 32-bit system. The first Pi Zero and the Pi Zero W have only a 32-bit processor.

The Python on the Pi must be 3.11 or later. A Pi Zero has no analog audio output. Use a USB audio adapter or an audio
HAT.

`arecord -l` lists input devices and `aplay -l` lists output devices. To make card 1 the ALSA default, create
`/etc/asound.conf`:

```
defaults.pcm.card 1
defaults.ctl.card 1
```

## Containers

The container must get the sound device (`--device /dev/snd`) and the identity file. The image needs the build tools
for `pyalsaaudio` and a command line audio player.

---
[← Architecture](architecture.md) · [Home](index.md) · [Next →](troubleshooting.md)
