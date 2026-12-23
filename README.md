# QUA Validation Lite

![Tests](https://github.com/adrien-allouche/qua-validation-lite/actions/workflows/tests.yml/badge.svg)

Pytest checks for Quantum Machines QUA configurations.

When working offline, the `qm-qua` SDK accepts a config with errors, for
example a pulse that points to a waveform that doesn't exist, or a pulse
length that is not a multiple of 4 ns. You only find out later, on the QOP
server. The idea here is to catch these errors earlier, in plain Python.

## What is checked

- every operation points to a defined pulse
- every pulse (I and Q) points to a defined waveform
- pulse length is at least 16 ns and a multiple of 4 ns
- every waveform has a known type and its required key (`sample` or `samples`)
- an arbitrary waveform has as many samples as the pulse length (1 sample per ns)

`validate_config(config)` runs all the checks and returns a list of errors:

```
Element 'qubit', operation 'x90': pulse 'x90_pulse' is not defined
Pulse 'const_pulse', channel 'Q': waveform 'ramp_wf' is not defined
Pulse 'x180_pulse': length 18 ns is not a multiple of the 4 ns clock cycle.
Waveform 'const_wf': type 'constant' requires key 'sample', got keys ['samples', 'type'] instead
Pulse 'x180_pulse', channel 'I': waveform 'x180_wf' has 39 samples, expected 40 (pulse length)
```

There is also a `gaussian()` function that builds a Gaussian waveform
(one sample per ns).

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Tests

Each check has a test on the valid config and a test on a broken one.
For pulse lengths I test the limits: 16, 20 and 320 ns pass, 10, 12, 17
and 18 ns fail. I also broke the code on purpose to make sure each test
actually fails when it should.

I write the code and tests myself, with Claude Code as a mentor and
reviewer.

## Next steps

Work in progress. Still to do:

- check amplitudes stay within ±0.5 V
- check the IQ envelope
- add GitHub Actions CI
