config = {
    "version": 1,
    "controllers": {
        "con1": {
            "analog_outputs": {1: {"offset": 0.0}, 2: {"offset": 0.0}},
        }
    },
    "elements": {
        "qubit": {
            "mixInputs": {
                "I": ("con1", 1),
                "Q": ("con1", 2),
                "lo_frequency": 5e9,
                "mixer": "mixer_qubit",
            },
            "intermediate_frequency": 50e6,
            "operations": {
                "const": "const_pulse",
                "x180": "x180_pulse",
            },
        }
    },
    # TODO: "pulses", "waveforms", "mixers"
    "pulses": {
        "const_pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {"I": "const_wf", "Q": "zero_wf"},
        },
        "x180_pulse": {
            "operation": "control",
            "length": 40,
            "waveforms": {"I": "x180_wf", "Q": "zero_wf"},
        },
    },
    "waveforms": {
        "const_wf": {
            "type": "constant",
            "sample": 0.2,
        },
        "zero_wf": {
            "type": "constant",
            "sample": 0.0,
        },
        "x180_wf": {
            "type": "constant",
            "sample": 0.3,
        },
    },
    "mixers": {
        "mixer_qubit": [
            {
                "intermediate_frequency": 50e6,
                "lo_frequency": 5e9,
                "correction": (1, 0, 0, 1),
            },
        ],
    }
}
