import streamlit as st


def show_info_box():
    st.info(
        "Use the controls in the sidebar to select a ticker (or multiple tickers), "
        "choose a time range, and click **Apply Filters** to generate charts."
    )
