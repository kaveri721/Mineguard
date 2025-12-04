"""
🔐 Login - MineGuard-3D Enhanced
User authentication page
"""

import streamlit as st
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from database_models import User
from auth_handler import verify_password, create_access_token
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

st.set_page_config(page_title="Login", page_icon="🔐", layout="wide")

# Load CSS
css_file = project_root / 'custom_styles.css'
if css_file.exists():
    with open(css_file,encoding='utf-8') as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# FIXED DATABASE PATH - now points to database folder
DATABASE_PATH = project_root / 'database' / 'mineguard.db'
DATABASE_URL = f'sqlite:///{DATABASE_PATH}'

def get_db_session():
    """Create database session"""
    engine = create_engine(DATABASE_URL, echo=False)
    Session = sessionmaker(bind=engine)
    return Session()

def authenticate_user(username, password):
    """Authenticate user credentials"""
    session = get_db_session()
    try:
        user = session.query(User).filter(User.username == username).first()

        if user and verify_password(password, user.password_hash):
            return user
        return None
    finally:
        session.close()

def main():
    """Main login page"""

    # Animated background
    st.markdown('<div class="animated-bg"></div>', unsafe_allow_html=True)

    # Header
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;" class="fade-in">
        <h1 style="font-size: 48px;" class="neon-glow">🔐 LOGIN</h1>
        <p style="font-size: 18px; color: #A0A0A0;">Access MineGuard-3D Enhanced</p>
    </div>
    """, unsafe_allow_html=True)

    # Check if already logged in
    if st.session_state.get('logged_in', False):
        st.success(f"✅ Already logged in as: **{st.session_state.get('username')}**")
        st.info("Use the sidebar to navigate to other pages")

        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("🚪 Logout", use_container_width=True):
                for key in list(st.session_state.keys()):
                    del st.session_state[key]
                st.rerun()
        return

    # Login form
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown("""
        <div style="background: rgba(38, 39, 48, 0.95); padding: 40px; border-radius: 20px; border: 2px solid #FF4B4B; box-shadow: 0 0 30px rgba(255, 75, 75, 0.3);">
        """, unsafe_allow_html=True)

        with st.form("login_form", clear_on_submit=False):
            st.markdown("### 👤 Enter Your Credentials")

            username = st.text_input(
                "Username",
                placeholder="Enter your username",
                help="Use 'admin' or 'user1' for demo"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password",
                help="Use 'admin123' or 'user123' for demo"
            )

            col_a, col_b = st.columns(2)
            with col_a:
                remember_me = st.checkbox("Remember me")
            with col_b:
                st.markdown("<div style='text-align: right;'><a href='#' style='color: #FF4B4B;'>Forgot password?</a></div>", unsafe_allow_html=True)

            submit = st.form_submit_button("🔓 LOGIN", use_container_width=True, type="primary")

            if submit:
                if not username or not password:
                    st.error("❌ Please enter both username and password")
                else:
                    with st.spinner("🔄 Authenticating..."):
                        user = authenticate_user(username, password)

                        if user:
                            # Store in session
                            st.session_state.logged_in = True
                            st.session_state.user_id = user.id
                            st.session_state.username = user.username
                            st.session_state.user_role = user.role
                            st.session_state.full_name = user.full_name

                            # Create JWT token
                            token = create_access_token({"sub": user.username, "role": user.role})
                            st.session_state.access_token = token

                            st.success(f"✅ Welcome back, **{user.full_name}**!")
                            st.balloons()

                            # Update last login
                            session = get_db_session()
                            try:
                                from datetime import datetime
                                user.last_login = datetime.now()
                                session.commit()
                            finally:
                                session.close()

                            st.info("🎯 Redirecting to dashboard...")
                            if user.role == 'admin':
                                st.switch_page("pages/3_Admin_Dashboard.py")  # ✅ Actually navigate
                            else:
                                st.switch_page("pages/4_User_Dashboard.py")

                        else:
                            st.error("❌ Invalid username or password")

        st.markdown("</div>", unsafe_allow_html=True)

        # Demo credentials
        st.markdown("---")
        st.info("""
        **🎮 Demo Credentials:**

        **Admin Access:**
        - Username: `admin`
        - Password: `admin123`

        **User Access:**
        - Username: `user1`
        - Password: `user123`
        """)

        # Register link
        st.markdown("""
        <div style="text-align: center; margin-top: 20px;">
            <p>Don't have an account? <a href="/Register" style="color: #FF4B4B;">Register here</a></p>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()