import streamlit as st

from credit_risk_modelling.front_end.utils import get_language, set_sidebar
from credit_risk_modelling.lang.language import TEXTS


st.set_page_config(page_title="🏠 Home Page")
set_sidebar()
wording = TEXTS[get_language()]["home_page"]

st.title(wording["title"])
st.text(wording["welcome"])
st.text(wording["choose_topic"])
