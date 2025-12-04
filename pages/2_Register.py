
"""
👤 Register Page - MineGuard-3D Enhanced
User registration with email validation
"""

import streamlit as st
import sys
import re
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from database_models import User
from auth_handler import AuthHandler

st.set_page_config(page_title="Register - MineGuard-3D", page_icon="👤", layout="centered")

# Load CSS
css_file = project_root / 'custom_styles.css'
if css_file.exists():
    with open(css_file,encoding='utf-8') as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Database setup
DATABASE_PATH = project_root / 'database' / 'mineguard.db'
DATABASE_URL = f'sqlite:///{DATABASE_PATH}'

def get_db_session():
    """Create database session"""
    engine = create_engine(DATABASE_URL, echo=False)
    Session = sessionmaker(bind=engine)
    return Session()

def validate_email(email: str) -> bool:
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password: str) -> tuple:
    """Validate password strength"""
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    if not re.search(r'[0-9]', password):
        return False, "Password must contain at least one number"
    return True, "Password is strong"

def check_user_exists(username: str, email: str) -> tuple:
    """Check if user already exists"""
    session = get_db_session()
    try:
        user_by_username = session.query(User).filter(User.username == username).first()
        user_by_email = session.query(User).filter(User.email == email).first()

        if user_by_username:
            return True, "Username already exists"
        if user_by_email:
            return True, "Email already registered"
        return False, ""
    finally:
        session.close()

def register_user(username, email, password, full_name, phone, department):
    """Register new user"""
    session = get_db_session()
    try:
        new_user = User(
            username=username,
            email=email,
            password_hash=AuthHandler.hash_password(password),
            full_name=full_name,
            role='user',
            phone=phone,
            department=department
        )
        session.add(new_user)
        session.commit()
        return True, "Registration successful!"
    except Exception as e:
        session.rollback()
        return False, f"Registration failed: {str(e)}"
    finally:
        session.close()

def main():
    """Main registration page"""

    # Animated header
    st.markdown("""
    <div class="animated-bg"></div>
    <div style="text-align: center; padding: 30px 0;" class="fade-in">
        <h1 style="font-size: 56px; margin-bottom: 10px;" class="neon-glow">
            👤 REGISTER
        </h1>
        <p style="font-size: 20px; color: #A0A0A0; font-family: Rajdhani, sans-serif;">
            Create Your MineGuard-3D Account
        </p>
        <div style="width: 100px; height: 3px; background: linear-gradient(90deg, #FF4B4B, #00D9FF); margin: 20px auto; border-radius: 2px;"></div>
    </div>
    """, unsafe_allow_html=True)

    # Registration form
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown('<div class="login-container slide-up">', unsafe_allow_html=True)

        # Check if already logged in
        if st.session_state.get('logged_in', False):
            st.success(f"✅ You are already logged in as **{st.session_state.username}**")
            if st.button("🏠 Go to Dashboard", use_container_width=True):
                st.switch_page("app.py")
        else:
            with st.form("registration_form", clear_on_submit=False):
                st.markdown("### 📝 Create Your Account")

                # Basic Information
                col_a, col_b = st.columns(2)
                with col_a:
                    username = st.text_input(
                        "Username *",
                        placeholder="Choose a username",
                        help="Minimum 4 characters, no spaces"
                    )
                with col_b:
                    full_name = st.text_input(
                        "Full Name *",
                        placeholder="Enter your full name"
                    )

                email = st.text_input(
                    "Email Address *",
                    placeholder="your.email@example.com",
                    help="Valid email required"
                )

                # Password fields
                col_c, col_d = st.columns(2)
                with col_c:
                    password = st.text_input(
                        "Password *",
                        type="password",
                        placeholder="Create strong password",
                        help="Min 8 chars, 1 uppercase, 1 lowercase, 1 number"
                    )
                with col_d:
                    confirm_password = st.text_input(
                        "Confirm Password *",
                        type="password",
                        placeholder="Re-enter password"
                    )

                # Additional Information
                col_e, col_f = st.columns(2)
                with col_e:
                    phone = st.text_input(
                        "Phone Number",
                        placeholder="+91-XXXXXXXXXX",
                        help="Optional - for SMS alerts"
                    )
                with col_f:
                    department = st.selectbox(
                        "Department",
                        ["Safety", "Operations", "Engineering", "Management", "Other"]
                    )

                # Terms & Conditions
                st.markdown("---")
                terms = st.checkbox("I agree to the Terms & Conditions and Privacy Policy")

                submit = st.form_submit_button("🚀 CREATE ACCOUNT", use_container_width=True)

                if submit:
                    # Validation
                    errors = []

                    if not username or len(username) < 4:
                        errors.append("Username must be at least 4 characters")
                    if ' ' in username:
                        errors.append("Username cannot contain spaces")
                    if not full_name:
                        errors.append("Full name is required")
                    if not email:
                        errors.append("Email is required")
                    elif not validate_email(email):
                        errors.append("Invalid email format")
                    if not password:
                        errors.append("Password is required")
                    else:
                        is_valid, msg = validate_password(password)
                        if not is_valid:
                            errors.append(msg)
                    if password != confirm_password:
                        errors.append("Passwords do not match")
                    if not terms:
                        errors.append("You must agree to the Terms & Conditions")

                    # Check if user exists
                    if not errors:
                        exists, msg = check_user_exists(username, email)
                        if exists:
                            errors.append(msg)

                    if errors:
                        for error in errors:
                            st.error(f"❌ {error}")
                    else:
                        with st.spinner("🔄 Creating your account..."):
                            success, message = register_user(
                                username, email, password, full_name, 
                                phone if phone else None, department
                            )

                            if success:
                                st.success("✅ " + message)
                                st.balloons()
                                st.info("🎉 You can now login with your credentials!")

                                if st.button("🔐 Go to Login", use_container_width=True):
                                    st.switch_page("pages/1_🔐_Login.py")
                            else:
                                st.error("❌ " + message)

            st.markdown("---")

            # Password requirements
            with st.expander("🔒 Password Requirements"):
                st.markdown("""
                Your password must contain:
                - At least **8 characters**
                - At least **1 uppercase** letter (A-Z)
                - At least **1 lowercase** letter (a-z)
                - At least **1 number** (0-9)

                **Strong password example:** `MineGuard2024!`
                """)

            # Login link
            st.markdown("""
            <div style="text-align: center; margin-top: 30px;">
                <p style="color: #A0A0A0;">
                    Already have an account? 
                    <a href="/1_🔐_Login" style="color: #FF4B4B; text-decoration: none; font-weight: 600;">Login here</a>
                </p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    # Benefits section
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("### 🎁 Benefits of Creating an Account")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="fade-in" style="text-align: center; padding: 20px; background: rgba(38, 39, 48, 0.6); border-radius: 15px; border: 1px solid #3D3D3D;">
            <div style="font-size: 48px;">📊</div>
            <h4>Personal Dashboard</h4>
            <p style="font-size: 14px; color: #A0A0A0;">Customized monitoring view</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="fade-in" style="text-align: center; padding: 20px; background: rgba(38, 39, 48, 0.6); border-radius: 15px; border: 1px solid #3D3D3D; animation-delay: 0.1s;">
            <div style="font-size: 48px;">🔔</div>
            <h4>Real-Time Alerts</h4>
            <p style="font-size: 14px; color: #A0A0A0;">Instant hazard notifications</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="fade-in" style="text-align: center; padding: 20px; background: rgba(38, 39, 48, 0.6); border-radius: 15px; border: 1px solid #3D3D3D; animation-delay: 0.2s;">
            <div style="font-size: 48px;">📈</div>
            <h4>Analytics Access</h4>
            <p style="font-size: 14px; color: #A0A0A0;">Historical data & trends</p>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
