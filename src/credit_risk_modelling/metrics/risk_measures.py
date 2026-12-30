import numpy as np


def compute_risk_measures_simulation(
    m: int, loss_distribution: np.ndarray, alpha: float
) -> tuple[float, float, float, float]:
    """Estimate risk measures from a simulated loss distribution.

    Args:
        m: number of simulations
        loss_distribution: simulated losses, sorted in ascending order
        alpha: confidence level

    Returns:
        Expected loss, loss standard deviation, expected shortfall and value at risk.
    """
    expected_loss = np.mean(loss_distribution)
    stdev_loss = np.std(loss_distribution)
    expected_shortfall = np.mean(loss_distribution[int(m * alpha) : m])
    value_at_risk = loss_distribution[int(m * alpha)]

    return expected_loss, stdev_loss, expected_shortfall, value_at_risk


def compute_risk_measure_analytic(
    N: int, alpha: float, pmf: np.ndarray, cdf: np.ndarray, c: float
) -> tuple[float, float]:
    """Compute exact risk measures from the distribution of the number of defaults.

    The number of defaults is discrete, so VaR is the smallest loss whose cumulative
    probability reaches alpha. The expected shortfall is the average loss over the worst
    (1 - alpha) of outcomes: only the part of the probability mass at VaR that lies
    beyond alpha belongs to the tail.

    Args:
        N: number of counterparties
        alpha: confidence level, between 0 and 1 (excluded)
        pmf: probability of observing 0, 1, ..., N defaults
        cdf: cumulative distribution of the number of defaults
        c: exposure, common to all counterparties

    Returns:
        Value at risk and expected shortfall.
    """
    number_defaults = np.arange(N + 1)
    # min() guards against a cdf ending slightly below 1 because of rounding
    var_defaults = min(int(np.searchsorted(cdf, alpha)), N)
    beyond_var = number_defaults > var_defaults
    tail_sum = np.dot(number_defaults[beyond_var], pmf[beyond_var])
    mass_at_var = cdf[var_defaults] - alpha
    expected_shortfall = (tail_sum + var_defaults * mass_at_var) / (1 - alpha)

    return float(c * var_defaults), float(c * expected_shortfall)
