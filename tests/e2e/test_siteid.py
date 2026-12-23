"""The site that `hivemind-mic-sat` reports to a real hivemind-core."""
import time
from unittest.mock import patch

import pytest
from click.testing import CliRunner
from hivemind_bus_client.identity import NodeIdentity
from hivescope.topology import TopologyBuilder
from json_database import JsonStorage

import hivemind_mic_sat


@pytest.mark.timeout(60)
@pytest.mark.parametrize("stored, options, expected", [
    ("office", ["--siteid", "kitchen"], "kitchen"),
    ("office", [], "office"),
    (None, ["--siteid", "kitchen"], "kitchen"),
    (None, [], "unknown"),
])
def test_server_receives_the_site(tmp_path, stored, options, expected):
    builder = TopologyBuilder()
    master = builder.add_master("M0", use_loopback=True)
    master.register_satellite("sat-key", password="sat-pass", allowed_types=[])
    builder.start_all()
    host, port = master.network_protocol.url.rstrip("/").rsplit(":", 1)
    identity = NodeIdentity(identity_file=JsonStorage(str(tmp_path / "identity.json")))
    if stored:
        identity.site_id = stored
    satellites = []
    try:
        # no microphone, no VAD, no sound: the run ends after the connection
        with patch.object(hivemind_mic_sat, "NodeIdentity", return_value=identity), \
             patch.object(hivemind_mic_sat, "OVOSMicrophoneFactory"), \
             patch.object(hivemind_mic_sat, "OVOSVADFactory"), \
             patch.object(hivemind_mic_sat, "AudioService"), \
             patch.dict("sys.modules", {"ovos_PHAL.service": None}), \
             patch.object(hivemind_mic_sat.HiveMindMicrophoneClient, "run",
                          lambda self: satellites.append(self)):
            result = CliRunner().invoke(hivemind_mic_sat.run, [
                "--host", host, "--port", port, "--key", "sat-key",
                "--password", "sat-pass", *options])
        assert result.exception is None, result.exception

        clients = master.hm_protocol.clients
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            sites = [c.sess.site_id for c in clients.values()]
            if sites == [expected]:
                break
            time.sleep(0.05)
        assert sites == [expected]
        if stored:
            assert identity.site_id == stored  # the option is for one run
    finally:
        for satellite in satellites:
            satellite.hm_bus.close()
        builder.stop_all()
