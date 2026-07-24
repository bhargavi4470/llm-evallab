import streamlit as st

def apply_custom_css():
    st.markdown("""
        <style>
        /* Main background and typography */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
            background-color: #fcfcfc;
            color: #1a1a24;
        }

        /* Sidebar Styling */
        [data-testid="stSidebar"] {
            background-color: #f4f5f7;
            border-right: 1px solid #e5e7eb;
        }
        
        /* HIDE DEFAULT STREAMLIT SIDEBAR NAVIGATION */
        [data-testid="stSidebarNav"] {
            display: none !important;
        }
        
        /* Hide default Streamlit top margin */
        .block-container {
            padding-top: 2rem !important;
        }
        
        /* Cards */
        .metric-card {
            background-color: #ffffff;
            border: 1px solid #e5e7eb;
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.02);
            display: flex;
            flex-direction: column;
            gap: 8px;
        }
        
        .metric-title {
            font-size: 0.8rem;
            color: #6b7280;
            text-transform: uppercase;
            font-weight: 600;
            letter-spacing: 0.05em;
        }
        
        .metric-value {
            font-size: 2rem;
            font-weight: 700;
            color: #111827;
        }
        
        .metric-delta {
            font-size: 0.85rem;
            font-weight: 600;
        }
        .delta-up { color: #10b981; }
        .delta-down { color: #ef4444; }
        
        /* Buttons */
        .stButton>button {
            background-color: #0b57d0;
            color: white;
            border-radius: 8px;
            font-weight: 500;
            border: none;
            padding: 0.5rem 1rem;
            width: 100%;
        }
        .stButton>button:hover {
            background-color: #0842a0;
            color: white;
        }
        
        /* Text areas */
        .stTextArea textarea {
            border-radius: 8px;
            border: 1px solid #e5e7eb;
            font-family: 'Inter', sans-serif;
            background-color: #ffffff;
        }
        
        /* Top Navigation Header Mock */
        .top-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding-bottom: 20px;
            border-bottom: 1px solid #e5e7eb;
            margin-bottom: 20px;
        }
        .header-search input {
            background: #f3f4f6;
            border: none;
            border-radius: 20px;
            padding: 8px 16px;
            width: 300px;
            outline: none;
        }
        .header-pills {
            display: flex;
            gap: 12px;
            align-items: center;
        }
        .pill {
            background: #f0f4f9;
            color: #0b57d0;
            padding: 4px 12px;
            border-radius: 16px;
            font-size: 0.85rem;
            font-weight: 500;
            border: 1px solid #d3e3fd;
        }
        
        /* Hide Streamlit header */
        header[data-testid="stHeader"] {
            display: none;
        }
        
        /* Output container */
        .output-container {
            border: 1px solid #e5e7eb;
            border-radius: 8px;
            background: #ffffff;
            height: 100%;
            display: flex;
            flex-direction: column;
        }
        .output-header {
            padding: 12px 16px;
            border-bottom: 1px solid #e5e7eb;
            display: flex;
            justify-content: space-between;
            align-items: center;
            background-color: #f8fafc;
            border-top-left-radius: 8px;
            border-top-right-radius: 8px;
        }
        .output-body {
            padding: 16px;
            flex-grow: 1;
            font-size: 0.95rem;
            line-height: 1.5;
            color: #374151;
        }
        .output-footer {
            padding: 12px 16px;
            border-top: 1px solid #e5e7eb;
            display: flex;
            justify-content: space-between;
            font-size: 0.8rem;
            color: #6b7280;
            background-color: #f8fafc;
            border-bottom-left-radius: 8px;
            border-bottom-right-radius: 8px;
        }
        .latency-good { color: #10b981; font-weight: 600; }
        .latency-warn { color: #f59e0b; font-weight: 600; }
        .latency-bad { color: #ef4444; font-weight: 600; }
        
        /* Custom Sidebar Links matching images */
        .custom-sidebar-link {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 10px 16px;
            color: #4b5563;
            text-decoration: none;
            font-weight: 500;
            font-size: 0.95rem;
            border-radius: 8px;
            margin-bottom: 4px;
            transition: all 0.2s;
        }
        .custom-sidebar-link:hover {
            background-color: #e5e7eb;
            color: #111827;
        }
        .custom-sidebar-link.active {
            background-color: #e8f0fe;
            color: #0b57d0;
            font-weight: 600;
        }
        
        </style>
    """, unsafe_allow_html=True)

def setup_page(active_page="Dashboard"):
    """
    Must be called at the beginning of every page.
    Sets up page config, CSS, and the custom sidebar.
    """
    st.set_page_config(
        page_title="LLM ResearchBench",
        page_icon="🔬",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    apply_custom_css()
    
    # Sidebar Logo
    st.sidebar.markdown("""
        <div style="display:flex; align-items:center; gap:10px; margin-bottom: 30px; margin-top: 10px;">
            <div style="background:#0b57d0; width:28px; height:28px; border-radius:6px; display:flex; align-items:center; justify-content:center; color:white; font-weight:bold; font-size:14px;">RB</div>
            <div>
                <h3 style="margin:0; font-size:1.2rem; color:#111827; letter-spacing:-0.02em;">ResearchBench</h3>
                <span style="font-size:0.65rem; color:#6b7280; text-transform:uppercase; letter-spacing:0.05em;">Premium AI Research</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Sidebar Navigation using st.page_link (which looks like native Streamlit but we removed native nav)
    # Actually, to make it perfectly match the icons and styling without the native sidebar nav, we use st.page_link.
    
    pages = [
        ("Dashboard", "pages/dashboard.py", "🧊"),
        ("Experiments", "pages/experiment.py", "⚗️"),
        ("Playground", "pages/playground.py", "🎮"),
        ("Benchmarks", "pages/comparison.py", "📊"),
        ("Reports", "pages/evaluation.py", "📋"),
        ("History", "pages/history.py", "🕒")
    ]
    
    for title, path, icon in pages:
        # Use native page link but style it via CSS if possible, but st.page_link handles current page well
        st.sidebar.page_link(path, label=title, icon=icon)

    st.sidebar.markdown("<br><br><br><br><br><br>", unsafe_allow_html=True)
    st.sidebar.markdown("---")
    
    # User Profile
    st.sidebar.markdown("""
        <div style="display:flex; align-items:center; gap:12px; padding:10px; margin-top:10px;">
            <div style="width:36px; height:36px; border-radius:50%; background:#94a3b8; display:flex; align-items:center; justify-content:center; color:white; font-weight:bold;">AT</div>
            <div>
                <div style="font-weight:600; font-size:0.9rem; color:#111827;">Dr. Aris Thorne</div>
                <div style="font-size:0.75rem; color:#6b7280;">Principal Lead</div>
            </div>
        </div>
    """, unsafe_allow_html=True)
