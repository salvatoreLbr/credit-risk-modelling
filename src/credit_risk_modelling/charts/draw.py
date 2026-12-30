import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

from matplotlib.axes import Axes
from matplotlib.figure import Figure


def draw_vertical_lines(ax: Axes, vertical_lines: dict[str, dict] | None) -> None:
    """Add labelled vertical lines to a chart.

    Args:
        ax: chart to draw on
        vertical_lines: maps each label to the keyword arguments of `Axes.axvline`
    """
    for label, line_options in (vertical_lines or {}).items():
        ax.axvline(label=label, **line_options)


def show_figure(fig: Figure, plot_chart_streamlit: bool, plot_chart: bool) -> None:
    """Show a figure in the web app or in a local window, then release it."""
    if plot_chart_streamlit:
        st.pyplot(fig)
    elif plot_chart:
        plt.show()
    plt.close(fig)


def get_probability_density_function_chart(
    distribution_value: np.ndarray,
    *,
    plot_chart_streamlit: bool,
    plot_chart: bool,
    bins: int = 30,
    title: str = "Distribution",
    x_label: str = "",
    vertical_line_dict: dict[str, dict] | None = None,
) -> None:
    """Draw a histogram that approximates the probability density function."""
    fig, ax = plt.subplots()
    ax.hist(distribution_value, bins, density=True, label="PDF")
    draw_vertical_lines(ax, vertical_line_dict)
    ax.set_title(title)
    ax.set_xlabel(x_label)
    ax.legend()
    show_figure(fig, plot_chart_streamlit, plot_chart)


def get_cumulative_distribution_function_chart(
    distribution_value: np.ndarray,
    *,
    plot_chart_streamlit: bool,
    plot_chart: bool,
    bins: int = 30,
    title: str = "Distribution",
    x_label: str = "",
    vertical_line_dict: dict[str, dict] | None = None,
) -> None:
    """Draw the cumulative distribution function."""
    count, bin_edges = np.histogram(distribution_value, bins)
    cdf = np.cumsum(count) / np.sum(count)

    fig, ax = plt.subplots()
    ax.plot(bin_edges[1:], cdf, label="CDF")
    draw_vertical_lines(ax, vertical_line_dict)
    ax.set_title(title)
    ax.set_xlabel(x_label)
    ax.legend()
    show_figure(fig, plot_chart_streamlit, plot_chart)
