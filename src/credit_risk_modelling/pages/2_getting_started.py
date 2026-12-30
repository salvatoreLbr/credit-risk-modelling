import numpy as np
import streamlit as st

from credit_risk_modelling.charts.draw import (
    get_cumulative_distribution_function_chart,
    get_probability_density_function_chart,
)
from credit_risk_modelling.front_end.utils import get_language, set_sidebar
from credit_risk_modelling.lang.language import TEXTS


st.set_page_config(page_title="Getting started")
set_sidebar()
wording = TEXTS[get_language()]["getting_started"]

st.header(wording["title"])
st.markdown(wording["risks"])
st.markdown(wording["applications"])
st.markdown(wording["losses"])
st.subheader(wording["distribution"])

sample = np.random.normal(0, 1, 1000)
vertical_line_dict = {
    "Tail": {"x": -2.75, "color": "r", "linestyle": "dashed"},
    "Mean": {"x": 0, "color": "b", "linestyle": "dashed"},
}
get_probability_density_function_chart(
    distribution_value=sample,
    plot_chart_streamlit=True,
    plot_chart=False,
    title="Probability Density Function",
    vertical_line_dict=vertical_line_dict,
)

st.markdown(wording["cdf_intro"])
get_cumulative_distribution_function_chart(
    distribution_value=sample,
    plot_chart_streamlit=True,
    plot_chart=False,
    title="Cumulative Distribution Function",
    vertical_line_dict=vertical_line_dict,
)
