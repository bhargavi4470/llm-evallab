import streamlit as st
import pandas as pd
from utils.ui import setup_page
setup_page("Reports")
from utils.storage import load_all_experiments

st.title("Evaluation Reports")
st.markdown("<p style='color:#6b7280; margin-top:-10px; margin-bottom:30px;'>Detailed metrics and exportable reports of all run experiments.</p>", unsafe_allow_html=True)

experiments = load_all_experiments()

if not experiments:
    st.info("No experiments found. Run an experiment first to see reports.")
else:
    # Flatten the experiments for display
    data = []
    for exp in experiments:
        timestamp = exp.get("timestamp", "Unknown")
        results = exp.get("results", {})
        config = exp.get("config", {})
        
        for model_name, metrics in results.items():
            if "error" in metrics:
                continue
            
            row = {
                "Timestamp": timestamp,
                "Model": model_name,
                "Latency (s)": round(metrics.get("latency_sec", 0), 2),
                "Tokens": metrics.get("generated_tokens", 0),
                "BLEU": round(metrics.get("bleu", 0), 4),
                "ROUGE-L": round(metrics.get("rougeL", 0), 4),
                "Semantic Sim": round(metrics.get("semantic_similarity", 0), 4)
            }
            data.append(row)
            
    df = pd.DataFrame(data)
    
    st.markdown("""
        <div style="background:white; border:1px solid #e5e7eb; border-radius:12px; padding:20px; margin-bottom: 24px;">
            <h4 style="margin:0; font-size:0.85rem; color:#6b7280; text-transform:uppercase; letter-spacing:0.05em; margin-bottom:16px;">All Evaluation Metrics</h4>
    """, unsafe_allow_html=True)
    
    st.dataframe(df, use_container_width=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Export options
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Export Data")
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="Download CSV",
            data=csv,
            file_name='llm_researchbench_metrics.csv',
            mime='text/csv',
        )
