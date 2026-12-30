from pathlib import Path

import pytest

from streamlit.testing.v1 import AppTest

import credit_risk_modelling

from credit_risk_modelling.data import load_default_probabilities, load_exposures
from credit_risk_modelling.lang.language import TEXTS


APP = Path(credit_risk_modelling.__file__).parent / "app.py"
GETTING_STARTED = "pages/2_getting_started.py"


@pytest.fixture
def app() -> AppTest:
    return AppTest.from_file(APP, default_timeout=60)


def test_home_page_changes_language(app):
    app.run()
    assert not app.exception
    assert app.title[0].value == TEXTS["it"]["home_page"]["title"]

    app.sidebar.selectbox[0].set_value("English").run()
    assert not app.exception
    assert app.title[0].value == TEXTS["en"]["home_page"]["title"]


def test_sidebar_links_to_every_page(app):
    app.run()
    labels = [link.proto.label for link in app.sidebar.get("page_link")]
    assert labels == [TEXTS["it"][page]["link"] for page in ("home_page", "getting_started")]


@pytest.mark.parametrize("page", ["pages/1_home_page.py", GETTING_STARTED])
def test_pages_open_without_a_session(app, page):
    app.switch_page(page).run()
    assert not app.exception


def test_language_is_kept_across_pages(app):
    app.run()
    app.sidebar.selectbox[0].set_value("English").run()
    app.switch_page(GETTING_STARTED).run()
    assert not app.exception
    assert app.header[0].value == TEXTS["en"]["getting_started"]["title"]


@pytest.mark.parametrize("lang_key", ["it", "en"])
def test_getting_started_shows_portfolio_losses(app, lang_key, monkeypatch):
    charts = []
    monkeypatch.setattr("streamlit.pyplot", lambda fig: charts.append(fig.axes[0]))
    app.session_state["lang_key"] = lang_key
    app.switch_page(GETTING_STARTED).run()
    assert not app.exception
    assert app.subheader[0].value == TEXTS[lang_key]["getting_started"]["distribution"]

    assert len(charts) == 2
    expected_loss = load_default_probabilities() @ load_exposures()
    for ax in charts:
        # The last three lines are the risk measures
        mean, value_at_risk, expected_shortfall = (line.get_xdata()[0] for line in ax.lines[-3:])
        assert mean == pytest.approx(expected_loss, rel=0.02)
        assert mean < value_at_risk < expected_shortfall
