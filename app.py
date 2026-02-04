import streamlit as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.ui import render_sidebar, render_single_view, render_comparison_view, render_background_view

st.set_page_config(
    page_title="Heuristics Search Visualization",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 10px 20px;
    }
</style>
""", unsafe_allow_html=True)

config = render_sidebar()

tab1, tab2, tab3 = st.tabs(["Single Algorithm", "Compare Algorithms", "Background"])

with tab1:
    render_single_view(config)

with tab2:
    render_comparison_view(config)

with tab3:
    render_background_view()
