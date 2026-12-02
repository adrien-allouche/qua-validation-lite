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

