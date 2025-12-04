
"""
MineGuard-3D Enhanced - Main Application
Entry point for the Streamlit application
"""

import streamlit as st
import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

# Page configuration
st.set_page_config(
    page_title="MineGuard-3D Enhanced",
    page_icon="🏔️",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/kaveri721/mineguard-3d',
        'Report a bug': 'https://github.com/kaveri721/mineguard-3d/issues',
        'About': """
        # MineGuard-3D Enhanced v2.0

        **Professional AI-Powered Mining Safety Monitoring System**

        Features:
        - Real-time multi-hazard monitoring
        - AI predictive analytics
        - 3D digital twin visualization
        - Video/Image CNN detection
        - Multi-user enterprise system

        Built with ❤️ for Mining Safety
        """
    }
)

# Load custom CSS
def load_css():
    css_file = project_root / 'frontend' / 'styles' / 'custom_styles.css'
    if css_file.exists():
        with open(css_file) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Initialize session state
def init_session_state():
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'user_id' not in st.session_state:
        st.session_state.user_id = None
    if 'username' not in st.session_state:
        st.session_state.username = None
    if 'role' not in st.session_state:
        st.session_state.role = None
    if 'page' not in st.session_state:
        st.session_state.page = 'login'

def main():
    """Main application logic"""
    # Load custom CSS
    load_css()

    # Initialize session state
    init_session_state()

    # Check if user is logged in
    if not st.session_state.logged_in:
        # Show login page
        st.markdown("""
        <div class="animated-bg"></div>
        <div style="text-align: center; padding: 50px 0;">
            <h1 style="font-size: 64px; margin-bottom: 20px;" class="neon-glow">
                🏔️ MINEGUARD-3D
            </h1>
            <p style="font-size: 24px; color: #A0A0A0; font-family: Rajdhani, sans-serif;">
                Enhanced AI-Powered Mining Safety Monitoring
            </p>
            <p style="font-size: 18px; color: #FF4B4B; margin-top: 20px;">
                ⚡ Real-Time Monitoring | 🤖 AI Predictions | 🌐 3D Digital Twin
            </p>
        </div>
        """, unsafe_allow_html=True)

        # Center the login form
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.info("👈 Please login using the sidebar to access the dashboard")

            st.success("""
            **🎮 Demo Credentials:**

            **Admin Access:**
            - Username: `admin`
            - Password: `admin123`

            **User Access:**
            - Username: `user1`
            - Password: `user123`
            """)

    else:
        # User is logged in, show main dashboard
        st.sidebar.success(f"✅ Logged in as **{st.session_state.username}** ({st.session_state.role})")

        # Logout button
        if st.sidebar.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_id = None
            st.session_state.username = None
            st.session_state.role = None
            st.rerun()

        # Main dashboard
        st.markdown(f"""
        <div style="text-align: center; padding: 30px 0;">
            <h1 class="neon-glow">🏔️ MineGuard-3D Enhanced</h1>
            <p style="font-size: 20px; color: #A0A0A0;">
                Welcome back, {st.session_state.username}!
            </p>
        </div>
        """, unsafe_allow_html=True)

        # Role-specific navigation
        if st.session_state.role == 'admin':
            st.info("👑 Admin Dashboard - Navigate using the sidebar pages")
        else:
            st.info("👤 User Dashboard - Navigate using the sidebar pages")

        # Quick stats
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Active Mines", "3", "+1")
        with col2:
            st.metric("Total Sensors", "144", "+8")
        with col3:
            st.metric("Active Alerts", "5", "+2")
        with col4:
            st.metric("System Status", "Online", "")

if __name__ == '__main__':
    main()
