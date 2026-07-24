import streamlit as st
from utils.config import SUPPORTED_MODELS
from utils.ui import setup_page
setup_page("Experiments")

# Top header
st.markdown("""
    <div class="top-header">
        <div style="display:flex; align-items:center; gap:12px;">
            <span style="color:#6b7280;">Project Alpha</span>
            <span style="color:#9ca3af;">›</span>
            <span style="color:#0b57d0; font-weight:600;">New Experiment</span>
        </div>
        <div class="header-pills">
            <div class="pill">v1.2.4_STABLE</div>
            <div style="cursor:pointer; color:#4b5563;">🔔</div>
            <div style="cursor:pointer; color:#4b5563;">❓</div>
        </div>
    </div>
""", unsafe_allow_html=True)

col_main, col_sidebar = st.columns([2.5, 1], gap="large")

with col_main:
    st.title("Experiment Setup")
    st.markdown("<p style='color:#6b7280; margin-top:-10px; margin-bottom:30px;'>Configure your model environment and prompt structure for comparative benchmarking.</p>", unsafe_allow_html=True)
    
    # Model Selection
    st.markdown("""
        <div style="border: 1px solid #e5e7eb; border-radius: 12px; padding: 24px; background: white; margin-bottom: 24px;">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:16px;">
                <h4 style="margin:0; font-size:0.85rem; color:#4b5563; text-transform:uppercase; letter-spacing:0.05em;">Select Models</h4>
                <span style="background:#e8f0fe; color:#0b57d0; padding:4px 8px; border-radius:12px; font-size:0.75rem; font-weight:600;">Selected</span>
            </div>
    """, unsafe_allow_html=True)
    
    # Use streamlit multiselect for functionality, but we will style it as standard for Streamlit
    selected_models = st.multiselect("Choose models to compare", list(SUPPORTED_MODELS.keys()), default=list(SUPPORTED_MODELS.keys())[:3], label_visibility="collapsed")
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # System Prompt
    st.markdown("""
        <h4 style="margin:0; margin-bottom:8px; font-size:0.85rem; color:#4b5563; text-transform:uppercase; letter-spacing:0.05em;">System Prompt</h4>
    """, unsafe_allow_html=True)
    system_prompt = st.text_area("System Prompt", value="You are an expert quantitative researcher. Provide rigorous, data-driven analysis for the following query. Format all outputs in structured markdown with valid citations where applicable.", height=120, label_visibility="collapsed")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # User Prompt
    st.markdown("""
        <h4 style="margin:0; margin-bottom:8px; font-size:0.85rem; color:#4b5563; text-transform:uppercase; letter-spacing:0.05em;">User Prompt</h4>
    """, unsafe_allow_html=True)
    user_prompt = st.text_area("User Prompt", value="Analyze the recent developments in multi-modal LLM architectures. Focus specifically on the efficiency of unified tokenizers versus separate vision-language encodings. Provide a comparison table of three state-of-the-art models.", height=200, label_visibility="collapsed")
    
    # Reference for Evaluation (Optional)
    st.markdown("""
        <h4 style="margin:0; margin-top:24px; margin-bottom:8px; font-size:0.85rem; color:#4b5563; text-transform:uppercase; letter-spacing:0.05em;">Reference Output (Optional for metrics)</h4>
    """, unsafe_allow_html=True)
    reference_prompt = st.text_area("Reference", placeholder="Provide a ground truth response to calculate BLEU and ROUGE scores...", height=100, label_visibility="collapsed")

with col_sidebar:
    st.markdown("""
        <div style="display:flex; align-items:center; gap:8px; margin-bottom:24px;">
            <span style="color:#0b57d0; font-size:1.2rem;">⎚</span>
            <span style="font-weight:700; font-size:0.9rem; color:#111827; letter-spacing:0.05em;">PARAMETERS</span>
        </div>
    """, unsafe_allow_html=True)
    
    temperature = st.slider("Temperature", min_value=0.0, max_value=2.0, value=0.7, step=0.1)
    st.markdown("<div style='display:flex; justify-content:space-between; font-size:0.7rem; color:#6b7280; text-transform:uppercase;'><span style='margin-top:-15px'>PRECISE</span><span style='margin-top:-15px'>CREATIVE</span></div><br>", unsafe_allow_html=True)
    
    max_tokens = st.slider("Max Tokens", min_value=128, max_value=8192, value=2048, step=128)
    st.markdown("<br>", unsafe_allow_html=True)
    
    top_p = st.slider("Top P", min_value=0.0, max_value=1.0, value=1.0, step=0.05)
    st.markdown("<br>", unsafe_allow_html=True)
    
    freq_penalty = st.slider("Frequency Penalty", min_value=0.0, max_value=2.0, value=0.0, step=0.1)
    st.markdown("<br>", unsafe_allow_html=True)
    
    parallel = st.toggle("Parallel Execution", value=True)
    store_artifacts = st.toggle("Store Artifacts", value=False)
    
    st.markdown("""
        <div style="background-color: #059669; color: white; padding: 16px; border-radius: 8px; font-size: 0.85rem; margin-top: 40px; margin-bottom: 16px;">
            <div style="display:flex; gap:8px;">
                <span style="font-size:1rem;">ℹ️</span>
                <span>Parallel execution on models will consume more VRAM but run faster.</span>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("RUN EXPERIMENT"):
        if not selected_models:
            st.error("Please select at least one model.")
        elif not user_prompt.strip():
            st.error("User prompt cannot be empty.")
        else:
            # Save configuration to session state
            st.session_state.experiment_config = {
                "models": selected_models,
                "system_prompt": system_prompt,
                "user_prompt": user_prompt,
                "reference_prompt": reference_prompt,
                "temperature": temperature,
                "max_tokens": max_tokens,
                "top_p": top_p,
                "freq_penalty": freq_penalty,
                "parallel": parallel
            }
            # Redirect to Playground
            st.switch_page("pages/playground.py")
