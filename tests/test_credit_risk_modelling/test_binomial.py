import math

import numpy as np
import pytest

from credit_risk_modelling.distributions.binomial import (
    independent_binomial_loss_distribution_analytic,
    independent_binomial_loss_distribution_simulation,
)


def test_analytic_matches_binomial_formula():
    N, p = 100, 0.01
    pmf, cdf = independent_binomial_loss_distribution_analytic(N, p)
    expected = [math.comb(N, k) * p**k * (1 - p) ** (N - k) for k in range(N + 1)]
    np.testing.assert_allclose(pmf, expected, rtol=1e-9)
    np.testing.assert_allclose(cdf, np.cumsum(expected), rtol=1e-9)


def test_analytic_handles_large_portfolios():
    N, p = 5000, 0.01
    pmf, _ = independent_binomial_loss_distribution_analytic(N, p)
    assert pmf.sum() == pytest.approx(1)
    assert np.dot(np.arange(N + 1), pmf) == pytest.approx(N * p)


@pytest.mark.parametrize("p", [-0.1, 0, 1, 1.1])
def test_analytic_rejects_invalid_probability(p):
    with pytest.raises(ValueError, match="strictly between 0 and 1"):
        independent_binomial_loss_distribution_analytic(10, p)


def test_simulation_is_sorted_and_weights_exposures():
    # The first counterparty never defaults, the others always do
    losses = independent_binomial_loss_distribution_simulation(
        3, 50, np.array([0, 1, 1]), np.array([100, 20, 3])
    )
    np.testing.assert_array_equal(losses, np.full(50, 23))

    np.random.seed(0)
    losses = independent_binomial_loss_distribution_simulation(
        10, 1000, np.full(10, 0.3), np.arange(10)
    )
    assert np.all(np.diff(losses) >= 0)
