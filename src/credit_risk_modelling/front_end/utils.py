import streamlit as st

from credit_risk_modelling.lang.language import TEXTS


LANGUAGES = {"Italiano": "it", "English": "en"}


def init_streamlit_session() -> None:
    if "lang_key" not in st.session_state:
        st.session_state["lang_key"] = "it"


def get_language() -> str:
    init_streamlit_session()
    return st.session_state["lang_key"]


def set_language() -> None:
    """Store the selected language. Called when the language selector changes."""
    st.session_state["lang_key"] = LANGUAGES[st.session_state["language_selector"]]


def set_sidebar() -> None:
    """Show the page links and the language selector."""
    lang_key = get_language()
    wording = TEXTS[lang_key]
    with st.sidebar:
        st.page_link("pages/1_home_page.py", label=wording["home_page"]["link"])
        st.page_link("pages/2_getting_started.py", label=wording["getting_started"]["link"])
        st.divider()
        st.selectbox(
            label=wording["language_select"],
            options=list(LANGUAGES),
            key="language_selector",
            on_change=set_language,
            index=list(LANGUAGES.values()).index(lang_key),
        )
