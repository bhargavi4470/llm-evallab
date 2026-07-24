import streamlit as st
import pandas as pd
from utils.ui import setup_page
setup_page("Dashboard")

# The top header HTML (mocking the search bar and project selection)
st.markdown("""
    <div class="top-header">
        <div class="header-search">
            <input type="text" placeholder="Search research, models, or logs..." disabled />
        </div>
        <div class="header-pills">
            <span style="font-size:0.85rem; color:#6b7280; font-weight:500;">Project:</span>
            <span style="color:#0b57d0; font-weight:600; font-size:0.9rem;">Project Alpha </span>
            <div class="pill">v1.2.4 Stable</div>
        </div>
    </div>
""", unsafe_allow_html=True)

st.title("Research Overview")
st.markdown("<p style='color:#6b7280; margin-top:-10px; margin-bottom:30px;'>Real-time telemetry and benchmarking performance across active model clusters.</p>", unsafe_allow_html=True)

# Layout for KPI cards and New Experiment button
col1, col2, col3, col4, col5 = st.columns([1,1,1,1, 1.2])

with col1:
    st.markdown("""
        <div class="metric-card">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div style="width:32px; height:32px; border-radius:8px; background:#e8f0fe; display:flex; align-items:center; justify-content:center; color:#0b57d0; font-weight:bold;">⚗️</div>
                <span class="metric-delta delta-up">↗ +12%</span>
            </div>
            <div class="metric-title" style="margin-top:10px;">EXPERIMENTS RUN</div>
            <div class="metric-value">1,284</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="metric-card">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div style="width:32px; height:32px; border-radius:8px; background:#e8f0fe; display:flex; align-items:center; justify-content:center; color:#0b57d0; font-weight:bold;">⚙️</div>
                <span class="metric-delta" style="color:#9ca3af;">Total</span>
            </div>
            <div class="metric-title" style="margin-top:10px;">MODELS COMPARED</div>
            <div class="metric-value">12</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class="metric-card">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div style="width:32px; height:32px; border-radius:8px; background:#e8f0fe; display:flex; align-items:center; justify-content:center; color:#0b57d0; font-weight:bold;">⏱️</div>
                <span class="metric-delta delta-down">↘ -24ms</span>
            </div>
            <div class="metric-title" style="margin-top:10px;">AVG LATENCY</div>
            <div class="metric-value">342 <span style="font-size:1rem; color:#6b7280; font-weight:500;">ms</span></div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
        <div class="metric-card">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div style="width:32px; height:32px; border-radius:8px; background:#e8f0fe; display:flex; align-items:center; justify-content:center; color:#0b57d0; font-weight:bold;">🌟</div>
                <span style="font-size:0.75rem; font-weight:700; color:#0b57d0;">Top Ranked</span>
            </div>
            <div class="metric-title" style="margin-top:10px;">BEST MODEL</div>
            <div class="metric-value">GPT-4o <span style="font-size:0.7rem; background:#475569; color:white; padding:2px 6px; border-radius:4px; vertical-align:middle;">SOTA</span></div>
        </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
    if st.button("+ New Experiment", use_container_width=True):
        st.switch_page("pages/experiment.py")

st.markdown("<br>", unsafe_allow_html=True)

# Tables area
col_left, col_right = st.columns([1.8, 1])

with col_left:
    st.markdown("""
        <div style="background:white; border:1px solid #e5e7eb; border-radius:12px; padding:20px;">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px;">
                <h3 style="margin:0; font-size:1.2rem; color:#111827;">Recent Experiments</h3>
                <a href="#" style="color:#0b57d0; text-decoration:none; font-size:0.9rem; font-weight:600;">View All</a>
            </div>
    """, unsafe_allow_html=True)
    
    # Mock data for recent experiments to match screenshot
    data = {
        "EXPERIMENT NAME": ["HumanEval-Pro-v2", "Math-Reasoning-Beta", "Long-Context-Retrieval", "Logic-Puzzles-v1", "Coding-Assistant-v4"],
        "MODEL": ["gpt-4o-2024-05-13", "claude-3-5-sonnet", "gemini-1.5-pro", "llama-3-70b", "gpt-4o-2024-05-13"],
        "DATE": ["24 May 2024", "23 May 2024", "22 May 2024", "21 May 2024", "20 May 2024"],
        "STATUS": ["Success", "Success", "Failed", "Success", "Success"],
        "ACCURACY": ["89.4%", "84.2%", "--", "78.9%", "91.1%"]
    }
    df = pd.DataFrame(data)
    
    # Render table as HTML for exact styling
    html_table = """
    <table style="width:100%; border-collapse: collapse; text-align:left; font-size:0.9rem;">
        <tr style="border-bottom: 1px solid #e5e7eb; color:#6b7280; font-size:0.75rem; text-transform:uppercase;">
            <th style="padding:12px 0;">Experiment Name</th>
            <th style="padding:12px 0;">Model</th>
            <th style="padding:12px 0;">Date</th>
            <th style="padding:12px 0;">Status</th>
            <th style="padding:12px 0; text-align:right;">Accuracy</th>
        </tr>
    """
    for i, row in df.iterrows():
        status_color = "#10b981" if row["STATUS"] == "Success" else "#ef4444"
        html_table += f"""
        <tr style="border-bottom: 1px solid #f3f4f6;">
            <td style="padding:16px 0; font-weight:600; color:#111827;">{row['EXPERIMENT NAME']}</td>
            <td style="padding:16px 0;"><span style="background:#f1f5f9; padding:4px 8px; border-radius:6px; font-family:monospace; font-size:0.8rem;">{row['MODEL']}</span></td>
            <td style="padding:16px 0; color:#6b7280;">{row['DATE']}</td>
            <td style="padding:16px 0;"><span style="color:{status_color}; font-weight:600;">● {row['STATUS']}</span></td>
            <td style="padding:16px 0; text-align:right; font-weight:700;">{row['ACCURACY']}</td>
        </tr>
        """
    html_table += "</table></div>"
    st.markdown(html_table, unsafe_allow_html=True)

with col_right:
    st.markdown("""
        <div style="background:white; border:1px solid #e5e7eb; border-radius:12px; padding:20px;">
            <h3 style="margin:0; font-size:1.2rem; color:#111827;">Leaderboard</h3>
            <div style="font-size:0.8rem; color:#6b7280; margin-bottom:24px;">HumanEval / MMLU Weighted</div>
            
            <!-- Rank 1 -->
            <div style="margin-bottom:16px;">
                <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
                    <div style="display:flex; gap:12px; align-items:center;">
                        <span style="font-size:1.2rem; font-weight:700; color:#9ca3af;">01</span>
                        <div>
                            <div style="font-weight:700; color:#111827;">GPT-4o</div>
                            <div style="font-size:0.75rem; color:#6b7280;">OpenAI</div>
                        </div>
                    </div>
                    <div style="font-weight:700; font-size:0.9rem;">91.2</div>
                </div>
                <div style="background:#e5e7eb; height:6px; border-radius:3px; width:100%;">
                    <div style="background:#0b57d0; height:100%; border-radius:3px; width:91%;"></div>
                </div>
            </div>
            
            <!-- Rank 2 -->
            <div style="margin-bottom:16px;">
                <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
                    <div style="display:flex; gap:12px; align-items:center;">
                        <span style="font-size:1.2rem; font-weight:700; color:#d1d5db;">02</span>
                        <div>
                            <div style="font-weight:700; color:#111827;">Claude 3.5 Sonnet</div>
                            <div style="font-size:0.75rem; color:#6b7280;">Anthropic</div>
                        </div>
                    </div>
                    <div style="font-weight:700; font-size:0.9rem;">88.7</div>
                </div>
                <div style="background:#e5e7eb; height:6px; border-radius:3px; width:100%;">
                    <div style="background:#3b82f6; height:100%; border-radius:3px; width:88%;"></div>
                </div>
            </div>
            
            <!-- Rank 3 -->
            <div style="margin-bottom:16px;">
                <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
                    <div style="display:flex; gap:12px; align-items:center;">
                        <span style="font-size:1.2rem; font-weight:700; color:#d1d5db;">03</span>
                        <div>
                            <div style="font-weight:700; color:#111827;">Gemini 1.5 Pro</div>
                            <div style="font-size:0.75rem; color:#6b7280;">Google</div>
                        </div>
                    </div>
                    <div style="font-weight:700; font-size:0.9rem;">85.4</div>
                </div>
                <div style="background:#e5e7eb; height:6px; border-radius:3px; width:100%;">
                    <div style="background:#3b82f6; height:100%; border-radius:3px; width:85%;"></div>
                </div>
            </div>
            
            <div style="text-align:center; margin-top:30px;">
                <a href="#" style="color:#0b57d0; font-weight:600; text-decoration:none; font-size:0.85rem; text-transform:uppercase; letter-spacing:0.05em;">Update Model List</a>
            </div>
        </div>
    """, unsafe_allow_html=True)
