import math

import numpy as np


def independent_binomial_loss_distribution_simulation(
    n: int, m: int, p: np.ndarray, c: np.ndarray
) -> np.ndarray:
    """Simulate the loss distribution of a portfolio with independent defaults.

    Args:
        n: number of counterparties
        m: number of simulations
        p: default probability of each counterparty
        c: exposure of each counterparty

    Returns:
        The simulated losses, sorted in ascending order.
    """
    u = np.random.uniform(0, 1, [m, n])
    default_indicator = np.where(u < p, 1, 0)
    loss_distribution = np.dot(default_indicator, c)

    return np.sort(loss_distribution)


def independent_binomial_loss_distribution_analytic(
    N: int, p: float
) -> tuple[np.ndarray, np.ndarray]:
    """Compute the exact distribution of the number of independent defaults.

    Probabilities are computed in log space, so large portfolios do not overflow.

    Args:
        N: number of counterparties
        p: default probability, common to all counterparties and strictly between 0 and 1

    Returns:
        The probability mass function and the cumulative distribution function.
    """
    if not 0 < p < 1:
        raise ValueError("p must be strictly between 0 and 1")

    pmf = np.array(
        [
            math.exp(
                math.lgamma(N + 1)
                - math.lgamma(k + 1)
                - math.lgamma(N - k + 1)
                + k * math.log(p)
                + (N - k) * math.log1p(-p)
            )
            for k in range(N + 1)
        ]
    )

    return pmf, np.cumsum(pmf)
