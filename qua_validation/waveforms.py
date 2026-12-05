import numpy as np


def gaussian(amplitude, length, sigma) -> list:
    """Return a Gaussian waveform as a list of `length` samples (one per ns),
    centered in the pulse, with peak value `amplitude` (in volts)."""
    t = np.arange(length)
    center = (length - 1) / 2

    samples = amplitude * np.exp(-(t - center) ** 2 / (2 * sigma ** 2))
    return samples.tolist()
