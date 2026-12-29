from pathlib import Path

import streamlit as st


st.set_page_config(
    page_title="うんちガンファイト",
    page_icon="💩",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"] {
        display: none;
    }
    [data-testid="stAppViewContainer"] > .main {
        padding: 0;
    }
    .block-container {
        max-width: 100%;
        padding: 0.5rem;
    }
    iframe[data-testid="stIFrame"] {
        height: calc(100dvh - 1rem) !important;
        min-height: 520px;
        max-height: 980px;
    }
    @media (max-width: 600px) {
        .block-container {
            padding: 0;
        }
        iframe[data-testid="stIFrame"] {
            height: 100dvh !important;
            min-height: 500px;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.iframe(
    Path(__file__).parent / "game.html",
    height=860,
    alt="うんちガンファイトのゲーム画面",
)
