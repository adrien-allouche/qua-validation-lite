from validators import find_missing_pulses


def test_find_missing_pulses_on_valid_config_returns_no_error(config):
    error_list = find_missing_pulses(config)
    assert error_list == [], f"Found errors in config: {error_list}"


def test_broken_config_returns_list_with_specific_errors(config):
    broken_operation = "const"
    missing_pulse = "new_form_pulse"
    config["elements"]["qubit"]["operations"][broken_operation] = missing_pulse

    error_list = find_missing_pulses(config)
    assert len(error_list) == 1, f"Expected exactly 1 error, got {len(error_list)}: {error_list}"

    error = error_list[0]
    assert broken_operation in error, f"Expected operation '{broken_operation}' in error message, got: {error}: {error}"
    assert missing_pulse in error, f"Expected pulse '{missing_pulse}' in error message, got: {error}"
