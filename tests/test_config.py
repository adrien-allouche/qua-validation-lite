





def test_config_has_all_required_sections(config):
    expected_keys = ["version", "controllers", "elements", "pulses", "waveforms", "mixers"]
    for key in expected_keys:
        assert key in config, f"Missing key '{key}' in config"
