import pytest

from qua_validation.config import X180_LENGTH_NS
from qua_validation.validators import find_missing_pulses, find_missing_waveforms, find_invalid_pulse_lengths, \
    validate_config, find_malformed_waveforms, find_sample_count_mismatches
from qua_validation import waveforms


def test_find_missing_pulses_on_valid_config_returns_no_error(config):
    error_list = find_missing_pulses(config)
    assert error_list == [], f"Found errors in config: {error_list}"


def test_find_missing_pulses_reports_operation_and_missing_pulse(config):
    broken_operation = "const"
    missing_pulse = "new_form_pulse"
    config["elements"]["qubit"]["operations"][broken_operation] = missing_pulse

    error_list = find_missing_pulses(config)
    assert len(error_list) == 1, f"Expected exactly 1 error, got {len(error_list)}: {error_list}"

    error = error_list[0]
    assert broken_operation in error, f"Expected operation '{broken_operation}' in error message, got: {error}"
    assert missing_pulse in error, f"Expected pulse '{missing_pulse}' in error message, got: {error}"


def test_find_missing_waveforms_on_valid_config_returns_no_error(config):
    error_list = find_missing_waveforms(config)
    assert error_list == [], f"Found errors in config: {error_list}"


def test_find_missing_waveforms_reports_pulse_channel_and_missing_waveform(config):
    broken_pulse = "x180_pulse"
    broken_channel = "Q"
    missing_waveform = "new_form_waveform"
    config["pulses"][broken_pulse]["waveforms"][broken_channel] = missing_waveform

    error_list = find_missing_waveforms(config)
    assert len(error_list) == 1, f"Expected exactly 1 error, got {len(error_list)}: {error_list}"

    error = error_list[0]

    assert broken_pulse in error, f"Expected pulse '{broken_pulse}' in error message, got: {error}"
    assert f"channel '{broken_channel}'" in error, f"Expected channel '{broken_channel}' in error message, got: {error}"
    assert missing_waveform in error, f"Expected waveform '{missing_waveform}' in error message, got: {error}"


@pytest.mark.parametrize("length", [16, 20, 320])
def test_find_invalid_pulse_lengths_accepts_valid_length(config, length):
    config["pulses"]["x180_pulse"]["length"] = length

    error_list = find_invalid_pulse_lengths(config)

    assert error_list == [], f"Valid length {length} ns was rejected: {error_list}"


@pytest.mark.parametrize(
    "length, expected_fragments",
    [
        pytest.param(12, ["shorter than"], id="12ns-too-short"),
        pytest.param(17, ["not a multiple"], id="17ns-off-clock-grid"),
        pytest.param(18, ["not a multiple"], id="18ns-even-but-off-grid"),
        pytest.param(10, ["shorter than", "not a multiple"], id="10ns-both-rules"),
    ],
)
def test_find_invalid_pulse_lengths_rejects_invalid_length(config, length, expected_fragments):
    config["pulses"]["x180_pulse"]["length"] = length

    error_list = find_invalid_pulse_lengths(config)

    assert len(error_list) == len(expected_fragments), (
        f"Length {length} ns: expected {len(expected_fragments)} error(s), "
        f"got {len(error_list)}: {error_list}"
    )
    for fragment in expected_fragments:
        assert any(fragment in error for error in error_list), (
            f"Length {length} ns: expected '{fragment}' in one of the errors, "
            f"got: {error_list}"
        )


def test_validate_config_on_valid_config_returns_no_error(config):
    error_list = validate_config(config)
    assert error_list == [], f"Found errors in config: {error_list}"


def test_validate_config_reports_errors_from_all_validators(config):
    missing_pulse = "ghost_pulse"
    config["elements"]["qubit"]["operations"]["x180"] = missing_pulse

    missing_waveform = "new_form_waveform"
    config["pulses"]["const_pulse"]["waveforms"]["Q"] = missing_waveform

    length = 18
    config["pulses"]["const_pulse"]["length"] = length

    malformed_waveform = "zero_wf"
    config["waveforms"][malformed_waveform] = {"type": "constant", "samples": [0.0]}

    mismatched_waveform = "x180_wf"
    config["waveforms"][mismatched_waveform]["samples"] = config["waveforms"][mismatched_waveform]["samples"][:39]

    expected_fragments = [
        f"pulse '{missing_pulse}' is not defined",
        f"waveform '{missing_waveform}' is not defined",
        f"length {length} ns is not a multiple of the",
        f"Waveform '{malformed_waveform}': type 'constant' requires key 'sample',",
        f"waveform '{mismatched_waveform}' has 39 samples, expected 40 (pulse length)",
    ]

    error_list = validate_config(config)

    assert len(error_list) == len(
        expected_fragments), f"Expected {len(expected_fragments)} errors, got {len(error_list)} in error_list: {error_list}"

    for fragment in expected_fragments:
        assert any(fragment in error for error in error_list), (
            f"Expected '{fragment}' in one of the errors, got: {error_list}"
        )


def test_find_malformed_waveforms_on_valid_config_returns_no_error(config):
    error_list = find_malformed_waveforms(config)
    assert error_list == [], f"Found errors in config: {error_list}"


@pytest.mark.parametrize(
    "waveform_name, broken_waveform, expected_fragments",
    [
        pytest.param(
            "const_wf",
            {"type": "constant", "samples": [0.2]},
            ["Waveform 'const_wf'", "type 'constant'", "requires key 'sample'"],
            id="constant-without-sample",
        ),
        pytest.param(
            "x180_wf",
            {"type": "arbitrary", "sample": 0.3},
            ["Waveform 'x180_wf'", "type 'arbitrary'", "requires key 'samples'"],
            id="arbitrary-without-samples",
        )
    ]
)
def test_find_malformed_waveforms_reports_missing_required_key(
        config, waveform_name, broken_waveform, expected_fragments
):
    config["waveforms"][waveform_name] = broken_waveform
    error_list = find_malformed_waveforms(config)

    assert len(error_list) == 1, f"Expected exactly one error, got: {error_list}"

    for fragment in expected_fragments:
        assert fragment in error_list[0], f"'{fragment}' not found in: {error_list[0]}"


def test_find_malformed_waveforms_reports_unknown_type(config):
    config["waveforms"]["const_wf"] = {"type": "triangle", "sample": 0.2}

    error_list = find_malformed_waveforms(config)

    assert len(error_list) == 1, f"Expected exactly one error, got: {error_list}"
    expected_fragments = [
        "Waveform 'const_wf'",
        "unknown type 'triangle'",
        "expected one of ['arbitrary', 'constant']",
    ]
    for fragment in expected_fragments:
        assert fragment in error_list[0], f"'{fragment}' not found in: {error_list[0]}"


def test_find_sample_count_mismatches_on_valid_config_return_no_error(config):
    error_list = find_sample_count_mismatches(config)
    assert error_list == [], f"Found errors in config: {error_list}"


def test_find_sample_count_mismatches_reports_wrong_samples_number(config):
    config["waveforms"]["x180_wf"]["samples"] = config["waveforms"]["x180_wf"]["samples"][:39]

    error_list = find_sample_count_mismatches(config)

    assert len(error_list) == 1, f"Expected exactly one error, got: {error_list}"
    expected_fragments = [
        "Pulse 'x180_pulse'",
        "channel 'I'",
        "waveform 'x180_wf'",
        "has 39 samples",
        "expected 40",
    ]
    for fragment in expected_fragments:
        assert fragment in error_list[0], f"'{fragment}' not found in: {error_list[0]}"


