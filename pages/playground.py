import streamlit as st
import pandas as pd
from utils.ui import setup_page
setup_page("Playground")
from models.inference import LLMRunner
from models.evaluation import evaluate_response
from utils.config import SUPPORTED_MODELS
from utils.storage import save_experiment
import json

# Initialize session state for experiment if not present
if "experiment_config" not in st.session_state:
    st.warning("No experiment configured. Redirecting to setup...")
    st.switch_page("pages/experiment.py")

config = st.session_state.experiment_config
models_to_run = config["models"]

st.markdown("""
    <div class="top-header" style="margin-bottom:10px;">
        <div style="display:flex; align-items:center; gap:12px;">
            <span style="color:#0b57d0; font-weight:600;">Project Alpha</span>
            <span style="color:#9ca3af;">›</span>
            <span style="color:#6b7280;">Experiments</span>
            <span style="color:#9ca3af;">›</span>
            <span style="color:#9ca3af; font-size:0.8rem;">v1.2.4</span>
        </div>
        <div class="header-search">
            <input type="text" placeholder="Search prompts..." disabled />
        </div>
    </div>
""", unsafe_allow_html=True)

col_title, col_actions = st.columns([1, 1])
with col_title:
    st.markdown("""
        <div style="display:flex; align-items:center; gap:12px;">
            <span style="color:#0b57d0; font-size:1.5rem;">✎</span>
            <h2 style="margin:0;">Prompt Engineering Canvas</h2>
        </div>
    """, unsafe_allow_html=True)
with col_actions:
    st.markdown("""
        <div style="display:flex; justify-content:flex-end; gap:16px; align-items:center;">
            <div style="cursor:pointer; color:#4b5563; font-weight:500; font-size:0.9rem;">⏱️ History</div>
            <div style="cursor:pointer; color:#4b5563; font-weight:500; font-size:0.9rem;">💾 Save Preset</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Prompt Display (Read-only view of what was submitted)
st.markdown(f"""
    <div style="border: 1px solid #e5e7eb; border-radius: 8px; margin-bottom: 16px; background: white;">
        <div style="display:flex; justify-content:space-between; padding: 8px 16px; border-bottom: 1px solid #e5e7eb; background: #f9fafb; border-radius: 8px 8px 0 0;">
            <span style="color:#6b7280; font-size:0.75rem; font-weight:600; text-transform:uppercase;">SYSTEM_PROMPT</span>
        </div>
        <div style="padding: 16px; font-family: monospace; color:#374151; font-size:0.9rem; white-space: pre-wrap;">
            {config.get("system_prompt", "")}
        </div>
    </div>
    
    <div style="border: 1px solid #e5e7eb; border-radius: 8px; margin-bottom: 32px; background: white;">
        <div style="display:flex; justify-content:space-between; padding: 8px 16px; border-bottom: 1px solid #e5e7eb; background: #f9fafb; border-radius: 8px 8px 0 0;">
            <span style="color:#6b7280; font-size:0.75rem; font-weight:600; text-transform:uppercase;">USER_INPUT</span>
        </div>
        <div style="padding: 16px; font-family: monospace; color:#374151; font-size:0.9rem; white-space: pre-wrap;">
            {config.get("user_prompt", "")}
        </div>
    </div>
""", unsafe_allow_html=True)

# Run Inference
@st.cache_data(show_spinner=False)
def run_models(_config):
    results = {}
    for m_name in _config["models"]:
        model_id = SUPPORTED_MODELS[m_name]
        runner = LLMRunner(m_name, model_id)
        res = runner.generate(
            prompt=_config["user_prompt"],
            system_prompt=_config["system_prompt"],
            temperature=_config["temperature"],
            max_tokens=_config["max_tokens"],
            top_p=_config["top_p"]
        )
        # Evaluate
        ref = _config.get("reference_prompt", "")
        if ref and "error" not in res:
            metrics = evaluate_response(res["response"], ref)
            res.update(metrics)
            
        results[m_name] = res
    
    # Save the whole experiment to history automatically
    exp_data = {
        "config": _config,
        "results": results
    }
    filepath = save_experiment(exp_data)
    # Store path in session state to use in evaluation/comparison
    st.session_state.last_experiment_path = filepath
    
    return results

with st.spinner("Running Inference on all selected models..."):
    inference_results = run_models(config)

st.session_state.inference_results = inference_results

# Display Outputs Side-by-Side
num_models = len(models_to_run)
if num_models > 0:
    # Add an extra column for "Add Comparison" UI
    cols = st.columns(num_models + 1)
    
    for idx, m_name in enumerate(models_to_run):
        with cols[idx]:
            res = inference_results[m_name]
            
            if "error" in res:
                st.error(f"Error running {m_name}: {res['error']}")
                continue
                
            latency_class = "latency-good" if res["latency_sec"] < 2.0 else ("latency-warn" if res["latency_sec"] < 5.0 else "latency-bad")
            
            st.markdown(f"""
                <div class="output-container">
                    <div class="output-header">
                        <div style="display:flex; gap:8px; align-items:center;">
                            <span style="background:#1f2937; color:white; padding:2px 8px; border-radius:4px; font-size:0.75rem; font-weight:700;">{m_name}</span>
                            <span style="font-weight:600; font-size:0.85rem; color:#111827;">Local/HF</span>
                        </div>
                        <div style="background:#dcfce7; color:#059669; padding:2px 8px; border-radius:12px; font-size:0.75rem; font-weight:600;">● Ready</div>
                    </div>
                    <div class="output-body">
                        {res["response"].replace(chr(10), '<br>')}
                    </div>
                    <div class="output-footer">
                        <div>
                            <div style="margin-bottom:4px;">TOKENS</div>
                            <div style="color:#111827; font-weight:600;">{res["generated_tokens"]}</div>
                        </div>
                        <div>
                            <div style="margin-bottom:4px;">LATENCY</div>
                            <div class="{latency_class}">{res["latency_sec"]:.2f} s</div>
                        </div>
                        <div style="display:flex; gap:12px; align-items:flex-end;">
                            <span style="cursor:pointer; font-size:1.1rem;" title="Copy">📋</span>
                            <span style="cursor:pointer; font-size:1.1rem;" title="Refresh">🔄</span>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
    with cols[-1]:
        st.markdown("""
            <div style="height:100%; min-height:400px; display:flex; flex-direction:column; align-items:center; justify-content:center; border:2px dashed #e5e7eb; border-radius:8px; background:#f9fafb; cursor:pointer;">
                <div style="width:48px; height:48px; border-radius:50%; border:2px solid #d1d5db; display:flex; align-items:center; justify-content:center; font-size:1.5rem; color:#9ca3af; margin-bottom:16px;">+</div>
                <h4 style="margin:0; color:#374151;">Add Comparison</h4>
                <p style="color:#6b7280; font-size:0.8rem; text-align:center; padding:0 20px; margin-top:8px;">Compare side-by-side with more models.</p>
            </div>
        """, unsafe_allow_html=True)
