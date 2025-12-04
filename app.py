import streamlit as st
from pathlib import Path
import streamlit.components.v1 as components

# ═══════════════════════════════════════════════════════════
# CRITICAL: Initialize theme FIRST
# ═══════════════════════════════════════════════════════════
if 'theme' not in st.session_state:
    st.session_state.theme = 'dark'

# ═══════════════════════════════════════════════════════════
# Page config - MUST be first Streamlit command
# ═══════════════════════════════════════════════════════════
st.set_page_config(
    page_title="MineGuard-3D Enhanced",
    page_icon="🏔️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ═══════════════════════════════════════════════════════════
# Load base CSS FIRST (for animations, effects, etc.)
# ═══════════════════════════════════════════════════════════
css_file = Path(__file__).parent / 'custom_styles.css'
if css_file.exists():
    with open(css_file, encoding='utf-8') as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════
# DYNAMIC THEME - Applied after CSS, overrides colors
# ═══════════════════════════════════════════════════════════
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

# ═══════════════════════════════════════════════════════════
# Main Content
# ═══════════════════════════════════════════════════════════
def main():
    # Animated header
    st.markdown("""
    <div style="text-align:center; padding: 40px 10px;">
        <h1 style="font-size: 4.5rem; filter: drop-shadow(0 8px 40px #2225aa91); 
                   font-family: 'Orbitron', sans-serif; letter-spacing: 4px; font-weight: 800;">
            🏔️ MINEGUARD-3D
        </h1>
        <span style="display:inline-block; font-size:1.35rem; color:#02e0fb; 
                     font-weight:600; letter-spacing:1.5px; 
                     background: linear-gradient(90deg,#160c46,#2984d0,#5beff6);
                     box-shadow:0 3px 18px #15f3f450; border-radius:10px; padding:7px 28px;">
            Enhanced AI-Powered Mining Safety Monitoring
        </span>
    </div>
    """, unsafe_allow_html=True)

    # Animated typing effect
    components.html("""
    <div id="typewrite" style="font-size:1.27rem; text-align:center; color:#FFD041; 
                              font-family:'Share Tech Mono',monospace; margin-bottom:18px;">
        <span id="typewriter-text"></span><span class="blinker">|</span>
    </div>
    <style>
    .blinker {
        animation: blink 0.7s infinite;
    }
    @keyframes blink {
        0%, 50% { opacity: 1; }
        51%, 100% { opacity: 0; }
    }
    </style>
    <script>
    const str = "Predicting hazards. Connecting beacons. Rendering 3D safety insights...";
    let i = 0;
    function typeWriter() {
        if (i < str.length) {
            document.getElementById("typewriter-text").innerHTML += str.charAt(i);
            i++;
            setTimeout(typeWriter, 52);
        }
    }
    setTimeout(typeWriter, 300);
    </script>
    """, height=60)

    # Features section
    st.markdown("""
    <div style="text-align: center; margin: 40px auto; max-width: 900px;">
        <div style="display: flex; justify-content: space-around; flex-wrap: wrap; gap: 30px;">
            <div style="flex: 1; min-width: 200px;">
                <div style="font-size: 48px;">⚡</div>
                <h3 style="color: #00D9FF;">Real-Time Monitoring</h3>
                <p style="color: #A0A0A0;">Live sensor data from multiple mine sites</p>
            </div>
            <div style="flex: 1; min-width: 200px;">
                <div style="font-size: 48px;">🤖</div>
                <h3 style="color: #00FF88;">AI Predictions</h3>
                <p style="color: #A0A0A0;">LSTM forecasting 24 hours ahead</p>
            </div>
            <div style="flex: 1; min-width: 200px;">
                <div style="font-size: 48px;">🌐</div>
                <h3 style="color: #FF4B4B;">3D Digital Twin</h3>
                <p style="color: #A0A0A0;">Interactive mine visualization</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.info("👋 Please use the sidebar to navigate to Login and access the dashboard")

# ═══════════════════════════════════════════════════════════
# THEME TOGGLE - Must be BEFORE main() call
# ═══════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("---")
    st.markdown("### ⚙️ Settings")
    
    # Show current theme
    if st.session_state.theme == 'dark':
        st.caption("🌙 Current: Dark Mode")
        if st.button("☀️ Switch to Light Mode", use_container_width=True, key="theme_btn"):
            st.session_state.theme = 'light'
            st.rerun()
    else:
        st.caption("☀️ Current: Light Mode")
        if st.button("🌙 Switch to Dark Mode", use_container_width=True, key="theme_btn"):
            st.session_state.theme = 'dark'
            st.rerun()

# ═══════════════════════════════════════════════════════════
# Run main content
# ═══════════════════════════════════════════════════════════
if __name__ == "__main__":
    main()
