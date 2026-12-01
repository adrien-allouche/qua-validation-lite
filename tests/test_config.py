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
    assert frequency_sum == pytest.approx(expected_frequency), f"{lo} + {if_} = {frequency_sum}, expected {expected_frequency}"


def test_mixer_frequencies_match_qubit(config):
    qubit = config["elements"]["qubit"]
    mixer_name = qubit["mixInputs"]["mixer"]
    mixer_calibration = config["mixers"][mixer_name][0]
    mixer_calibration_if = mixer_calibration["intermediate_frequency"]
    qubit_if = qubit["intermediate_frequency"]

    assert mixer_calibration_if == qubit_if, f"Mixer '{mixer_name}' IF is {mixer_calibration_if}, but qubit IF is {qubit_if}"

    mixer_calibration_lo = mixer_calibration["lo_frequency"]
    qubit_lo = qubit["mixInputs"]["lo_frequency"]

    assert mixer_calibration_lo == qubit_lo, f"Mixer '{mixer_name}' LO is {mixer_calibration_lo}, but qubit LO is {qubit_lo}"


@pytest.mark.parametrize(
    "pulse_name, expected_length",
    [
        ("const_pulse", 100),
        ("x180_pulse", 40),
    ],
)
def test_pulse_has_expected_length(config, pulse_name, expected_length):
    actual_pulse_length = config["pulses"][pulse_name]["length"]
    assert actual_pulse_length == expected_length, f"Pulse '{pulse_name}' has actual length {actual_pulse_length} ns, but expected length is {expected_length} ns"



