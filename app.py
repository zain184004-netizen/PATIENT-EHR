"""Medivora AI - entry point.  Run with:  streamlit run app.py"""
import streamlit as st

import config

st.set_page_config(page_title=config.APP_NAME, page_icon="🩺", layout="wide")

from database.db import init_db          # noqa: E402
from utils.ui import inject_css          # noqa: E402
from views import dashboard, explorer, login, patients, predict, signup  # noqa: E402

init_db()
inject_css()
st.session_state.setdefault("user", None)
st.session_state.setdefault("auth_page", "login")


def main():
    user = st.session_state.user
    if user is None:
        left, mid, right = st.columns([1, 1.2, 1])
        with mid:
            (login if st.session_state.auth_page == "login" else signup).render()
        return

    with st.sidebar:
        st.markdown("<div class='brand'>🩺 Medivora AI</div>", unsafe_allow_html=True)
        st.write(f"Signed in as **{user['full_name']}**")
        page = st.radio("Navigation", ["Dashboard", "Patients (EHR)", "Risk Predictor", "Data Explorer"])
        if st.button("Log out"):
            st.session_state.user = None
            st.session_state.auth_page = "login"
            st.rerun()

    if page == "Dashboard":
        dashboard.render(user)
    elif page == "Patients (EHR)":
        patients.render(user)
    elif page == "Risk Predictor":
        predict.render()
    else:
        explorer.render()


main()
