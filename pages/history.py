import streamlit as st
import json
from utils.ui import setup_page
setup_page("History")
from utils.storage import load_all_experiments

st.title("Experiment History")
st.markdown("<p style='color:#6b7280; margin-top:-10px; margin-bottom:30px;'>Review past experiments and configurations.</p>", unsafe_allow_html=True)

experiments = load_all_experiments()

if not experiments:
    st.info("No experiment history found.")
else:
    for exp in experiments:
        timestamp = exp.get("timestamp", "Unknown")
        config = exp.get("config", {})
        
        with st.expander(f"Experiment: {timestamp}"):
            st.markdown("### Configuration")
            st.json(config)
            
            st.markdown("### Results Summary")
            results = exp.get("results", {})
            for m_name, res in results.items():
                if "error" in res:
                    st.error(f"{m_name}: {res['error']}")
                else:
                    st.success(f"{m_name} - Latency: {res.get('latency_sec', 0):.2f}s - Tokens: {res.get('generated_tokens', 0)}")
