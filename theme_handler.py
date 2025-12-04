"""
Shared Theme Handler for MineGuard-3D Enhanced
Use this in all pages for consistent theming
"""

import streamlit as st

def init_and_apply_theme():
    """Initialize and apply theme - ONE function does everything"""
    
    # Initialize theme if not set
    if 'theme' not in st.session_state:
        st.session_state.theme = 'dark'
    
    # Apply theme CSS
    if st.session_state.theme == 'dark':
        st.markdown("""
        <style>
        /* Dark Theme Override */
        body, .main, .block-container, [data-testid="stAppViewContainer"] {
            background: #080D18 !important;
            color: #FAFAFA !important;
        }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0E1245 60%, #111b4d 100%) !important;
            border-right: 2px solid #13fbe1 !important;
        }
        [data-testid="stSidebarNav"] li a {
            color: #00D9FF !important;
            font-weight: 700 !important;
            font-size: 1.05rem !important;
        }
        [data-testid="stSidebarNav"] li a:hover {
            background: rgba(0, 255, 136, 0.15) !important;
            color: #00FF88 !important;
        }
        [data-testid="stSidebarNav"] li a[aria-current="page"] {
            background: rgba(255, 75, 75, 0.25) !important;
            color: #FF4B4B !important;
            border-left: 5px solid #FF4B4B !important;
        }
        .stTabs [data-baseweb="tab-list"] {
            background: #0E1245 !important;
        }
        .stTabs [data-baseweb="tab"] {
            color: #00D9FF !important;
        }
        h1, h2, h3, h4, h5, h6 {
            color: #FAFAFA !important;
        }
        [data-testid="stMetricValue"] {
            color: #00D9FF !important;
        }
        </style>
        """, unsafe_allow_html=True)
    else:  # Light mode
        st.markdown("""
        <style>
        /* Light Theme Override */
        body, .main, .block-container, [data-testid="stAppViewContainer"] {
            background: #F0F2F6 !important;
            color: #262730 !important;
        }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #FFFFFF 60%, #F0F2F6 100%) !important;
            border-right: 2px solid #0068C9 !important;
        }
        [data-testid="stSidebarNav"] li a {
            color: #0068C9 !important;
            font-weight: 700 !important;
            font-size: 1.05rem !important;
        }
        [data-testid="stSidebarNav"] li a:hover {
            background: rgba(0, 104, 201, 0.1) !important;
            color: #FF4B4B !important;
        }
        [data-testid="stSidebarNav"] li a[aria-current="page"] {
            background: rgba(255, 75, 75, 0.15) !important;
            color: #FF4B4B !important;
            border-left: 5px solid #FF4B4B !important;
        }
        .stTabs [data-baseweb="tab-list"] {
            background: #FFFFFF !important;
            border: 1px solid #E0E0E0 !important;
        }
        .stTabs [data-baseweb="tab"] {
            color: #0068C9 !important;
        }
        h1, h2, h3, h4, h5, h6 {
            color: #262730 !important;
        }
        </style>
        """, unsafe_allow_html=True)
