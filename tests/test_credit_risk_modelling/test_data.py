import numpy as np
import pytest

from credit_risk_modelling.data import load_default_probabilities, load_exposures


def test_sample_portfolio_is_valid():
    default_probabilities = load_default_probabilities()
    exposures = load_exposures()
    assert default_probabilities.shape == exposures.shape == (100,)
    assert np.all((default_probabilities > 0) & (default_probabilities < 1))
    assert np.all(exposures > 0)
    # Total stated in the web app
    assert exposures.sum() == pytest.approx(1000)
