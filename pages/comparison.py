import streamlit as st
import pandas as pd
from utils.ui import setup_page
setup_page("Benchmarks")
import plotly.express as px
import plotly.graph_objects as go

st.markdown("""
    <div class="top-header" style="margin-bottom:10px;">
        <div style="display:flex; align-items:center; gap:12px;">
            <span style="color:#6b7280;">Project Alpha</span>
            <span style="color:#9ca3af;">›</span>
            <span style="color:#6b7280;">Experiments</span>
            <span style="color:#9ca3af;">›</span>
            <span style="color:#0b57d0; font-weight:600;">v1.2.4</span>
        </div>
        <div style="display:flex; gap:16px; align-items:center;">
            <span style="color:#4b5563; cursor:pointer;">🔔</span>
            <span style="color:#4b5563; cursor:pointer;">❓</span>
            <button style="background:#0b57d0; color:white; border:none; padding:8px 16px; border-radius:8px; font-weight:600; cursor:pointer;">📥 Export Dataset</button>
        </div>
    </div>
""", unsafe_allow_html=True)

st.title("Model Comparison")
st.markdown("<p style='color:#6b7280; margin-top:-10px; margin-bottom:30px;'>Benchmarking frontier models across core LLM performance dimensions.</p>", unsafe_allow_html=True)

# Top 3 Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
        <div style="background:white; border:1px solid #0b57d0; border-left:4px solid #0b57d0; border-radius:12px; padding:20px; box-shadow:0 2px 4px rgba(0,0,0,0.02);">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:8px;">
                <span style="font-size:0.75rem; color:#6b7280; font-weight:600; text-transform:uppercase;">Overall Leader</span>
                <span style="background:#d3e3fd; color:#0b57d0; padding:2px 8px; border-radius:12px; font-weight:700; font-size:0.85rem;">98.2</span>
            </div>
            <div style="font-size:1.5rem; font-weight:700; color:#111827; margin-bottom:16px;">GPT-4o</div>
            <div style="color:#10b981; font-weight:600; font-size:0.85rem;">↗ +2.4% vs prev version</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div style="background:white; border:1px solid #e5e7eb; border-radius:12px; padding:20px; box-shadow:0 2px 4px rgba(0,0,0,0.02);">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:8px;">
                <span style="font-size:0.75rem; color:#6b7280; font-weight:600; text-transform:uppercase;">Efficiency King</span>
                <span style="background:#d3e3fd; color:#0b57d0; padding:2px 8px; border-radius:12px; font-weight:700; font-size:0.85rem;">124 t/s</span>
            </div>
            <div style="font-size:1.5rem; font-weight:700; color:#111827; margin-bottom:16px;">Llama-3-70B</div>
            <div style="color:#4b5563; font-size:0.85rem;">Lowest latency per token output.</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div style="background:white; border:1px solid #e5e7eb; border-radius:12px; padding:20px; box-shadow:0 2px 4px rgba(0,0,0,0.02);">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:8px;">
                <span style="font-size:0.75rem; color:#6b7280; font-weight:600; text-transform:uppercase;">Semantic Peak</span>
                <span style="background:#a7f3d0; color:#059669; padding:2px 8px; border-radius:12px; font-weight:700; font-size:0.85rem;">0.941</span>
            </div>
            <div style="font-size:1.5rem; font-weight:700; color:#111827; margin-bottom:16px;">Claude 3.5 Sonnet</div>
            <div style="color:#059669; font-weight:600; font-size:0.85rem;">✓ Highest ROUGE-L score recorded</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Main chart and table area
col_chart, col_table = st.columns([1, 1.8])

with col_chart:
    st.markdown("""
        <div style="background:white; border:1px solid #e5e7eb; border-radius:12px; padding:20px; height: 100%;">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px;">
                <h4 style="margin:0; font-size:0.85rem; color:#6b7280; text-transform:uppercase; letter-spacing:0.05em;">Metric Distribution</h4>
                <span style="color:#9ca3af;">ⓘ</span>
            </div>
    """, unsafe_allow_html=True)
    
    # Generate Radar Chart
    categories = ['Accuracy', 'Latency', 'Reasoning', 'Coding', 'Creativity']
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=[0.9, 0.8, 0.85, 0.95, 0.7],
        theta=categories,
        fill='toself',
        name='GPT-4o',
        line_color='#0b57d0'
    ))
    fig.add_trace(go.Scatterpolar(
        r=[0.85, 0.9, 0.88, 0.8, 0.95],
        theta=categories,
        fill='none',
        name='Claude 3.5',
        line_color='#3b82f6',
        line_dash='dash'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=False, range=[0, 1])
        ),
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5),
        margin=dict(l=20, r=20, t=20, b=20),
        height=350,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )
    
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

with col_table:
    st.markdown("""
        <div style="background:white; border:1px solid #e5e7eb; border-radius:12px; padding:20px; height: 100%;">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px;">
                <h4 style="margin:0; font-size:0.85rem; color:#6b7280; text-transform:uppercase; letter-spacing:0.05em;">Comparative Raw Data</h4>
                <div style="display:flex; gap:12px; color:#4b5563;">
                    <span style="cursor:pointer;">≍</span>
                    <span style="cursor:pointer;">⋮</span>
                </div>
            </div>
    """, unsafe_allow_html=True)
    
    # Fetch real data if available from session state
    if "inference_results" in st.session_state:
        # Use real data
        results = st.session_state.inference_results
        
        html_table = """
        <table style="width:100%; border-collapse: collapse; text-align:left; font-size:0.9rem;">
            <tr style="border-bottom: 1px solid #e5e7eb; color:#6b7280; font-size:0.75rem; text-transform:uppercase;">
                <th style="padding:12px 0;">Model ID</th>
                <th style="padding:12px 0; text-align:right;">Latency (ms)</th>
                <th style="padding:12px 0; text-align:right;">Tokens</th>
                <th style="padding:12px 0; text-align:right;">BLEU</th>
                <th style="padding:12px 0; text-align:right;">ROUGE</th>
                <th style="padding:12px 0; text-align:right;">Semantic</th>
            </tr>
        """
        for m_name, res in results.items():
            if "error" in res:
                continue
                
            latency_ms = int(res["latency_sec"] * 1000)
            tokens = res["generated_tokens"]
            bleu = res.get("bleu", 0.0)
            rouge = res.get("rougeL", 0.0)
            sem = res.get("semantic_similarity", 0.0)
            
            html_table += f"""
            <tr style="border-bottom: 1px solid #f3f4f6;">
                <td style="padding:16px 0; font-weight:600; color:#111827;">{m_name}</td>
                <td style="padding:16px 0; text-align:right;">{latency_ms}ms</td>
                <td style="padding:16px 0; text-align:right;">{tokens}</td>
                <td style="padding:16px 0; text-align:right;">{bleu:.3f}</td>
                <td style="padding:16px 0; text-align:right;">{rouge:.3f}</td>
                <td style="padding:16px 0; text-align:right;"><span style="background:#dcfce7; color:#059669; padding:2px 8px; border-radius:12px;">{sem:.3f}</span></td>
            </tr>
            """
    else:
        # Fallback Mock Data matching screenshot
        html_table = """
        <table style="width:100%; border-collapse: collapse; text-align:left; font-size:0.9rem;">
            <tr style="border-bottom: 1px solid #e5e7eb; color:#6b7280; font-size:0.75rem; text-transform:uppercase;">
                <th style="padding:12px 0;">Model ID</th>
                <th style="padding:12px 0; text-align:right;">Latency (ms)</th>
                <th style="padding:12px 0; text-align:right;">Token Usage</th>
                <th style="padding:12px 0; text-align:right;">BLEU</th>
                <th style="padding:12px 0; text-align:right;">ROUGE</th>
                <th style="padding:12px 0; text-align:right;">Semantic</th>
            </tr>
            <tr style="border-bottom: 1px solid #f3f4f6;">
                <td style="padding:16px 0; font-weight:600; color:#111827;"><span style="background:#1f2937; color:white; padding:2px 4px; border-radius:4px; font-size:0.7rem; margin-right:8px;">GPT-4O</span>gpt-4o-2024-05-13</td>
                <td style="padding:16px 0; text-align:right;">420ms</td>
                <td style="padding:16px 0; text-align:right;">1.2k</td>
                <td style="padding:16px 0; text-align:right;">0.824</td>
                <td style="padding:16px 0; text-align:right;">0.892</td>
                <td style="padding:16px 0; text-align:right;"><span style="background:#dcfce7; color:#059669; padding:2px 8px; border-radius:12px;">0.962</span></td>
            </tr>
            <tr style="border-bottom: 1px solid #f3f4f6;">
                <td style="padding:16px 0; font-weight:600; color:#111827;"><span style="background:#1f2937; color:white; padding:2px 4px; border-radius:4px; font-size:0.7rem; margin-right:8px;">CL35</span>claude-3-5-sonnet</td>
                <td style="padding:16px 0; text-align:right;">385ms</td>
                <td style="padding:16px 0; text-align:right;">1.1k</td>
                <td style="padding:16px 0; text-align:right;">0.831</td>
                <td style="padding:16px 0; text-align:right;">0.914</td>
                <td style="padding:16px 0; text-align:right;"><span style="background:#dcfce7; color:#059669; padding:2px 8px; border-radius:12px;">0.941</span></td>
            </tr>
            <tr style="border-bottom: 1px solid #f3f4f6;">
                <td style="padding:16px 0; font-weight:600; color:#111827;"><span style="background:#1f2937; color:white; padding:2px 4px; border-radius:4px; font-size:0.7rem; margin-right:8px;">L370</span>llama-3-70b-instruct</td>
                <td style="padding:16px 0; text-align:right; color:#059669; font-weight:700;">110ms</td>
                <td style="padding:16px 0; text-align:right;">0.9k</td>
                <td style="padding:16px 0; text-align:right;">0.765</td>
                <td style="padding:16px 0; text-align:right;">0.798</td>
                <td style="padding:16px 0; text-align:right;"><span style="background:#e0e7ff; color:#4f46e5; padding:2px 8px; border-radius:12px;">0.884</span></td>
            </tr>
        """
        
    html_table += """
        </table>
        <div style="display:flex; justify-content:space-between; align-items:center; margin-top:20px; padding-top:16px; border-top:1px solid #e5e7eb;">
            <span style="color:#6b7280; font-size:0.85rem;">Displaying latest models</span>
            <button style="background:white; border:1px solid #d1d5db; border-radius:8px; padding:6px 12px; font-weight:600; color:#374151; font-size:0.85rem; cursor:pointer;">View All Parameters</button>
        </div>
    </div>
    """
    st.markdown(html_table, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Performance Analysis & Category Badges
col_text, col_badges = st.columns([1.5, 1])

with col_text:
    st.markdown("""
        <h3 style="margin:0; margin-bottom:12px; font-size:1.2rem; color:#111827;">Performance Analysis</h3>
        <p style="color:#4b5563; font-size:0.95rem; line-height:1.6;">
            Current testing indicates that <strong>GPT-4o</strong> maintains a lead in semantic coherence, 
            though <strong>Llama-3-70B</strong> offers a significant latency advantage for throughput-heavy tasks. 
            Cost-per-token analysis suggests a transition to <strong>Claude 3.5 Sonnet</strong> for coding-specific benchmarks.
        </p>
    """, unsafe_allow_html=True)

with col_badges:
    st.markdown("""
        <div style="background:#f8fafc; border:1px solid #e5e7eb; border-radius:12px; padding:20px;">
            <div style="display:flex; justify-content:space-between; margin-bottom:16px;">
                <span style="font-size:0.75rem; color:#6b7280; font-weight:600; text-transform:uppercase;">Category Badges</span>
                <span style="font-size:0.7rem; color:#9ca3af; text-transform:uppercase;">Latest Update: 14:00 UTC</span>
            </div>
            <div style="display:flex; flex-wrap:wrap; gap:12px;">
                <span style="border:1px solid #d1d5db; background:white; color:#111827; padding:4px 12px; border-radius:16px; font-size:0.85rem; font-weight:500;">⚡ Speed: Llama-3</span>
                <span style="border:1px solid #d1d5db; background:white; color:#111827; padding:4px 12px; border-radius:16px; font-size:0.85rem; font-weight:500;">⭐ Logic: GPT-4o</span>
                <span style="border:1px solid #d1d5db; background:white; color:#111827; padding:4px 12px; border-radius:16px; font-size:0.85rem; font-weight:500;">‹› Code: Sonnet 3.5</span>
                <span style="border:1px solid #d1d5db; background:white; color:#111827; padding:4px 12px; border-radius:16px; font-size:0.85rem; font-weight:500;">$ ROI: GPT-4o-mini</span>
                <span style="border:1px solid #d1d5db; background:white; color:#111827; padding:4px 12px; border-radius:16px; font-size:0.85rem; font-weight:500;">🔮 Creative: Gemini Pro</span>
            </div>
        </div>
    """, unsafe_allow_html=True)
