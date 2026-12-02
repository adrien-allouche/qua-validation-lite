from validators import find_missing_pulses, find_missing_waveforms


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
