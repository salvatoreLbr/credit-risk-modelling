import numpy as np
import pytest

from credit_risk_modelling.distributions.binomial import (
    independent_binomial_loss_distribution_analytic,
    independent_binomial_loss_distribution_simulation,
)
from credit_risk_modelling.metrics.risk_measures import (
    compute_risk_measure_analytic,
    compute_risk_measures_simulation,
)


def test_analytic_on_hand_computed_distribution():
    # Worst 20% of outcomes: 2 defaults with probability 10%, 1 default for the other 10%
    pmf = np.array([0.6, 0.3, 0.1])
    var, expected_shortfall = compute_risk_measure_analytic(2, 0.8, pmf, np.cumsum(pmf), 10)
    assert var == 10
    assert expected_shortfall == pytest.approx(15)


def test_analytic_scales_with_exposure():
    pmf, cdf = independent_binomial_loss_distribution_analytic(100, 0.01)
    unit = compute_risk_measure_analytic(100, 0.95, pmf, cdf, 1)
    scaled = compute_risk_measure_analytic(100, 0.95, pmf, cdf, 10)
    np.testing.assert_allclose(scaled, np.multiply(unit, 10))


@pytest.mark.parametrize("alpha", [0.95, 0.99])
def test_analytic_agrees_with_simulation(alpha):
    np.random.seed(0)
    n, m, p, c = 100, 100_000, 0.01, 10
    pmf, cdf = independent_binomial_loss_distribution_analytic(n, p)
    var, expected_shortfall = compute_risk_measure_analytic(n, alpha, pmf, cdf, c)

    losses = independent_binomial_loss_distribution_simulation(n, m, np.full(n, p), np.full(n, c))
    simulated = compute_risk_measures_simulation(m, losses, alpha)

    assert simulated[0] == pytest.approx(n * p * c, rel=0.02)
    assert simulated[1] == pytest.approx(c * np.sqrt(n * p * (1 - p)), rel=0.02)
    assert simulated[2] == pytest.approx(expected_shortfall, rel=0.02)
    assert simulated[3] == var
