from qua_validation.waveforms import gaussian

X180_LENGTH_NS = 40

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
    "pulses": {
        "const_pulse": {
            "operation": "control",
            "length": 100,
            "waveforms": {"I": "const_wf", "Q": "zero_wf"},
        },
        "x180_pulse": {
            "operation": "control",
            "length": X180_LENGTH_NS,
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
            "type": "arbitrary",
            "samples": gaussian(0.3, X180_LENGTH_NS, X180_LENGTH_NS / 5),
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
