import numpy as np
import streamlit as st

from credit_risk_modelling.charts.draw import (
    get_cumulative_distribution_function_chart,
    get_probability_density_function_chart,
)
from credit_risk_modelling.data import load_default_probabilities, load_exposures
from credit_risk_modelling.distributions.binomial import (
    independent_binomial_loss_distribution_simulation,
)
from credit_risk_modelling.front_end.utils import get_language, set_sidebar
from credit_risk_modelling.lang.language import TEXTS
from credit_risk_modelling.metrics.risk_measures import compute_risk_measures_simulation


ALPHA = 0.95
SIMULATIONS = 100_000
BINS = 60


@st.cache_data
def simulate_losses() -> np.ndarray:
    """Simulate the losses of the sample portfolio, sorted in ascending order."""
    default_probabilities = load_default_probabilities()
    return independent_binomial_loss_distribution_simulation(
        len(default_probabilities), SIMULATIONS, default_probabilities, load_exposures()
    )


st.set_page_config(page_title="Getting started")
set_sidebar()
wording = TEXTS[get_language()]["getting_started"]

st.header(wording["title"])
st.markdown(wording["risks"])
st.markdown(wording["applications"])
st.markdown(wording["losses"])
st.subheader(wording["distribution"])
st.markdown(wording["portfolio"])

losses = simulate_losses()
expected_loss, _, expected_shortfall, value_at_risk = compute_risk_measures_simulation(
    SIMULATIONS, losses, ALPHA
)
risk_measure_lines = {
    f"{wording['expected_loss']}: {expected_loss:.1f}": {"x": expected_loss, "color": "tab:green"},
    f"VaR {ALPHA:.0%}: {value_at_risk:.1f}": {
        "x": value_at_risk,
        "color": "tab:orange",
        "linestyle": "dashed",
    },
    f"Expected shortfall {ALPHA:.0%}: {expected_shortfall:.1f}": {
        "x": expected_shortfall,
        "color": "tab:red",
        "linestyle": "dotted",
    },
}
get_probability_density_function_chart(
    distribution_value=losses,
    plot_chart_streamlit=True,
    plot_chart=False,
    bins=BINS,
    title=wording["pdf_title"],
    x_label=wording["loss"],
    vertical_line_dict=risk_measure_lines,
)

st.markdown(wording["cdf_intro"])
get_cumulative_distribution_function_chart(
    distribution_value=losses,
    plot_chart_streamlit=True,
    plot_chart=False,
    bins=BINS,
    title=wording["cdf_title"],
    x_label=wording["loss"],
    vertical_line_dict=risk_measure_lines,
)
