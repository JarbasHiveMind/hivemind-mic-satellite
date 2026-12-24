"""A refusal by a real hivemind-core reaches the satellite's log."""
import time
from unittest.mock import patch

import pytest
from click.testing import CliRunner
from hivemind_bus_client.identity import NodeIdentity
from hivemind_bus_client.message import HiveMessage, HiveMessageType
from hivemind_bus_client.serialization import HiveMindBinaryPayloadType
from hivescope.topology import TopologyBuilder
from json_database import JsonStorage
from ovos_bus_client.message import Message

import hivemind_mic_sat


@pytest.fixture
def denied_satellite(tmp_path):
    builder = TopologyBuilder()
    master = builder.add_master("M0", use_loopback=True)
    master.register_satellite("sat-key", password="sat-pass", allowed_types=[])
    builder.start_all()
    host, port = master.network_protocol.url.rstrip("/").rsplit(":", 1)
    identity = NodeIdentity(identity_file=JsonStorage(str(tmp_path / "identity.json")))
    satellites = []
    try:
        with patch.object(hivemind_mic_sat, "NodeIdentity", return_value=identity), \
             patch.object(hivemind_mic_sat, "OVOSMicrophoneFactory"), \
             patch.object(hivemind_mic_sat, "OVOSVADFactory"), \
             patch.object(hivemind_mic_sat, "AudioService"), \
             patch.dict("sys.modules", {"ovos_PHAL.service": None}), \
             patch.object(hivemind_mic_sat.HiveMindMicrophoneClient, "run",
                          lambda self: satellites.append(self)):
            result = CliRunner().invoke(hivemind_mic_sat.run, [
                "--host", host, "--port", port, "--key", "sat-key",
                "--password", "sat-pass"])
        assert result.exception is None, result.exception
        yield satellites[0]
    finally:
        for satellite in satellites:
            satellite.hm_bus.close()
        builder.stop_all()


def _refused(bus, send, log):
    """Send twice, wait for both refusals and return the warnings about them."""
    denials = []
    bus.on_mycroft("hive.policy.denied", denials.append)
    send()
    send()
    deadline = time.monotonic() + 10
    while len(denials) < 2 and time.monotonic() < deadline:
        time.sleep(0.05)
    assert len(denials) == 2, "the server did not refuse both messages"
    time.sleep(0.5)
    return [str(c.args[0]) for c in log.call_args_list if "denied" in str(c.args[0])]


@pytest.mark.timeout(60)
def test_a_refused_message_type_is_logged_once(denied_satellite):
    bus = denied_satellite.hm_bus
    with patch.object(hivemind_mic_sat.LOG, "warning") as log:
        warned = _refused(bus, lambda: bus.emit(HiveMessage(
            HiveMessageType.BUS, payload=Message("speak:synth", {"utterance": "hi"}))), log)

    assert len(warned) == 1, warned
    assert "hivemind-core denied 'speak:synth'" in warned[0]
    assert "hivemind-core allow-msg speak:synth" in warned[0]


@pytest.mark.timeout(60)
def test_refused_audio_is_logged_once(denied_satellite):
    bus = denied_satellite.hm_bus
    kind = HiveMindBinaryPayloadType.RAW_AUDIO
    frame = HiveMessage(HiveMessageType.BINARY, payload=b"\0\0", bin_type=kind,
                        metadata={"sample_rate": 16000, "sample_width": 2})
    with patch.object(hivemind_mic_sat.LOG, "warning") as log:
        warned = _refused(bus, lambda: bus.emit(frame, binary_type=kind), log)

    assert len(warned) == 1, warned
    assert "'binary'" in warned[0] and "hivemind-core allow-msg <type>" in warned[0]
