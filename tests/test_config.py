import pytest


def test_config_has_all_required_sections(config):
    expected_keys = ["version", "controllers", "elements", "pulses", "waveforms", "mixers"]
    for key in expected_keys:
        assert key in config, f"Missing key '{key}' in config"


def test_qubit_frequency_is_5_05_ghz(config):
    expected_frequency = 5.05e9
    qubit = config["elements"]["qubit"]
    lo = qubit["mixInputs"]["lo_frequency"]
    if_ = qubit["intermediate_frequency"]
    frequency_sum = lo + if_
    assert lo + if_ == pytest.approx(expected_frequency), f"{lo} + {if_} = {frequency_sum}, expected {expected_frequency}"
