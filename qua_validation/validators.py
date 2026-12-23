MIN_PULSE_LENGTH_NS = 16
CLOCK_CYCLE_NS = 4
REQUIRED_WAVEFORM_KEY = {"constant": "sample", "arbitrary": "samples"}

def find_missing_pulses(config):
    """Return a list of error messages, one per operation whose pulse
    is not defined in config["pulses"]. Empty list = no error."""
    error_list = []

    for element_name, element_params in config["elements"].items():
        for operation, pulse_name in element_params["operations"].items():
            if pulse_name not in config["pulses"]:
                error_message = (
                    f"Element '{element_name}', operation '{operation}': " 
                    f"pulse '{pulse_name}' is not defined"
                )
                error_list.append(error_message)

    return error_list

def find_missing_waveforms(config):
    """Return a list of error messages, one per pulse channel whose
    waveform is not defined in config["waveforms"]. Empty list = no error."""
    error_list = []

    for pulse_name, pulse_params in config["pulses"].items():
        for channel, waveform_name in pulse_params["waveforms"].items():
            if waveform_name not in config["waveforms"]:
                error_message = (
                    f"Pulse '{pulse_name}', channel '{channel}': "
                    f"waveform '{waveform_name}' is not defined"
                )
                error_list.append(error_message)

    return error_list


def find_invalid_pulse_lengths(config):
    """Return a list of error messages, one per pulse whose
    length is not a multiple of 4 ns and/or shorter than 16 ns. Empty list = no error.
    """
    error_list = []

    for pulse_name, pulse_params in config["pulses"].items():
        length = pulse_params["length"]
        if length < MIN_PULSE_LENGTH_NS:
            error_message = f"Pulse '{pulse_name}': length {length} ns is shorter than the minimum {MIN_PULSE_LENGTH_NS} ns."
            error_list.append(error_message)
        if length % CLOCK_CYCLE_NS != 0:
            error_message = f"Pulse '{pulse_name}': length {length} ns is not a multiple of the {CLOCK_CYCLE_NS} ns clock cycle."
            error_list.append(error_message)

    return error_list


def find_malformed_waveforms(config):
    """Return an error for each waveform with an unknown type or a missing required key."""
    error_list = []
    for waveform_name, waveform_params in config["waveforms"].items():
        waveform_type = waveform_params.get("type")

        if waveform_type not in REQUIRED_WAVEFORM_KEY:
            error_list.append(
                f"Waveform '{waveform_name}': unknown type '{waveform_type}', "
                f"expected one of {sorted(REQUIRED_WAVEFORM_KEY)}"
            )
            continue

        required_key = REQUIRED_WAVEFORM_KEY[waveform_type]
        if required_key not in waveform_params:
            error_list.append(
                f"Waveform '{waveform_name}': type '{waveform_type}' requires key "
                f"'{required_key}', got keys {sorted(waveform_params)} instead"
            )

    return error_list


def find_sample_count_mismatches(config):
    """Return a list of error messages, one per sample count mismatch."""
    error_list = []
    for pulse_name, pulse_params in config["pulses"].items():
        for channel, waveform_name in pulse_params["waveforms"].items():
            waveform = config["waveforms"].get(waveform_name)
            if waveform is None:
                continue
            if waveform.get("type") != "arbitrary" or "samples" not in waveform:
                continue
            sample_count = len(waveform["samples"])
            if sample_count != pulse_params["length"]:
                error_message = f"Pulse '{pulse_name}', channel '{channel}': waveform '{waveform_name}' has {sample_count} samples, expected {pulse_params['length']} (pulse length)"
                error_list.append(error_message)
    return error_list


VALIDATORS = [find_missing_pulses, find_missing_waveforms, find_invalid_pulse_lengths, find_malformed_waveforms, find_sample_count_mismatches]


def validate_config(config):
    """Validate the config and return a list of errors."""
    error_list = []

    for validator in VALIDATORS:
        errors = validator(config)
        error_list.extend(errors)

    return error_list

