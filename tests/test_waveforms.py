import pytest

from qua_validation.waveforms import gaussian

# Design choice: with sigma = length / 5, edges are about 5 % of the amplitude.
MAX_EDGE_RATIO = 0.1


@pytest.mark.parametrize("length", [40, 41])
def test_gaussian_has_one_sample_per_ns(length):
    amplitude = 0.3
    sigma = length / 5
    samples = gaussian(
        amplitude=amplitude,
        sigma=sigma,
        length=length
    )

    assert len(samples) == length, f"Expected sample length to be {length}, but got {len(samples)}"


@pytest.mark.parametrize("length", [40, 41])
def test_gaussian_is_symmetric(length):
    amplitude = 0.3
    sigma = length / 5
    samples = gaussian(
        amplitude=amplitude,
        sigma=sigma,
        length=length
    )

    inverted_samples = samples[::-1]

    assert samples == pytest.approx(inverted_samples), (
        f"Gaussian of length {length} is not symmetric: "
        f"first samples {samples[:3]}, last samples reversed {inverted_samples[:3]}"
    )


@pytest.mark.parametrize("amplitude", [-0.5, 0.1, 0.3])
def test_gaussian_peak_matches_amplitude(amplitude):
    length = 40
    sigma = length / 5
    samples = gaussian(
        amplitude=amplitude,
        sigma=sigma,
        length=length
    )

    peak = max(abs(sample) for sample in samples)

    assert peak <= abs(amplitude), f"Peak value is greater than amplitude: {peak} greater than {amplitude}"

    assert peak == pytest.approx(abs(amplitude), rel=0.01)

    signed_peak = max(samples, key=abs)
    assert (signed_peak < 0) == (amplitude < 0), (
        f"Peak {signed_peak} has the wrong sign for amplitude {amplitude}"
    )


def test_gaussian_edges_are_close_to_zero():
    length = 40
    sigma = length / 5
    amplitude = 0.3
    samples = gaussian(amplitude=amplitude, sigma=sigma, length=length)
    max_edge = MAX_EDGE_RATIO * abs(amplitude)

    assert abs(samples[0]) < max_edge, f"First sample {samples[0]} V exceeds {max_edge} V"
    assert abs(samples[-1]) < max_edge, f"Last sample {samples[-1]} V exceeds {max_edge} V"
