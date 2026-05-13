# ============================================
# Oil & Gas Decline Curve Analysis Dashboard
# Streamlit + Plotly + Arps Decline Models
# ============================================

import streamlit as st
import pandas as pd
import numpy as np
from scipy.optimize import curve_fit
import plotly.graph_objects as go

# ------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------
st.set_page_config(
    page_title="Oilfield Decline Curve Analysis",
    layout="wide"
)

st.title("🛢️ Decline Curve Analysis Dashboard")
st.markdown("Arps Decline Curve Analysis for Oil & Gas Wells")

# ------------------------------------------------
# SIDEBAR INPUTS
# ------------------------------------------------
st.sidebar.header("Input Parameters")

model_type = st.sidebar.selectbox(
    "Select Decline Model",
    ["Exponential", "Harmonic", "Hyperbolic"]
)

forecast_months = st.sidebar.slider(
    "Forecast Period (Months)",
    12,
    240,
    60
)

uploaded_file = st.sidebar.file_uploader(
    "Upload Production Data CSV",
    type=["csv"]
)

# ------------------------------------------------
# SAMPLE DATA
# ------------------------------------------------
def create_sample_data():
    months = np.arange(0, 36)

    qi = 5000
    di = 0.08

    rate = qi * np.exp(-di * months)

    df = pd.DataFrame({
        "Month": months,
        "Rate": rate
    })

    return df

# ------------------------------------------------
)