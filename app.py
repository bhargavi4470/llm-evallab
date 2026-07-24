import streamlit as st
from utils.ui import setup_page

setup_page("Dashboard")

# If running app.py directly, redirect to Dashboard
st.switch_page("pages/dashboard.py")
