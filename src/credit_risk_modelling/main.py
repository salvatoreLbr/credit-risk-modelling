from pathlib import Path

import numpy as np

from credit_risk_modelling.charts.draw import (
    get_cumulative_distribution_function_chart,
)
from credit_risk_modelling.distributions.binomial import (
    independent_binomial_loss_distribution_analytic,
    independent_binomial_loss_distribution_simulation,
)
from credit_risk_modelling.metrics.risk_measures import (
    compute_risk_measure_analytic,
    compute_risk_measures_simulation,
)


DATA_DIR = Path(__file__).resolve().parents[2] / "static" / "data"


def main() -> None:
    alpha = 0.95
    n = 100
    exposure = 10

    print("Analytic model, same default probability for every counterparty")
    pmf, cdf = independent_binomial_loss_distribution_analytic(n, p=0.01)
    value_at_risk, expected_shortfall = compute_risk_measure_analytic(n, alpha, pmf, cdf, exposure)
    print("value_at_risk:", value_at_risk)
    print("expected_shortfall:", expected_shortfall)

    print("\nSimulation, one default probability per counterparty")
    m = 1_000_000
    default_probabilities = np.load(DATA_DIR / "default_probabilities.npy")
    exposures = np.full(n, exposure)
    sorted_loss_distribution = independent_binomial_loss_distribution_simulation(
        n, m, default_probabilities, exposures
    )
    (
        expected_loss,
        stdev_loss,
        expected_shortfall,
        value_at_risk,
    ) = compute_risk_measures_simulation(m, sorted_loss_distribution, alpha)
    print("expected_loss:", expected_loss)
    print("stdev_loss:", stdev_loss)
    print("value_at_risk:", value_at_risk)
    print("expected_shortfall:", expected_shortfall)

    get_cumulative_distribution_function_chart(
        distribution_value=sorted_loss_distribution,
        plot_chart_streamlit=False,
        plot_chart=True,
        title="Cumulative Distribution Function",
    )


if __name__ == "__main__":
    main()
