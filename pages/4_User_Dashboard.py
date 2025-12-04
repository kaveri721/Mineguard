
"""
📊 User Dashboard - MineGuard-3D Enhanced  
Personal monitoring view for regular users
"""

import streamlit as st
import sys
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import random

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from database_models import User, Mine, Sensor, SensorData, Alert

st.set_page_config(page_title="User Dashboard", page_icon="📊", layout="wide")

# Load CSS
css_file = project_root / 'custom_styles.css'
if css_file.exists():
    with open(css_file,encoding='utf-8') as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Database setup
DATABASE_PATH = project_root / 'database' / 'mineguard.db'
DATABASE_URL = f'sqlite:///{DATABASE_PATH}'

def get_db_session():
    engine = create_engine(DATABASE_URL, echo=False)
    Session = sessionmaker(bind=engine)
    return Session()

# Authentication check
if not st.session_state.get('logged_in', False):
    st.error("🔒 Please login to access this page")
    st.stop()

def main():
    """Main user dashboard"""

    session = get_db_session()

    try:
        # Get current user
        user = session.query(User).filter(User.id == st.session_state.user_id).first()

        # Header
        st.markdown(f"""
        <div class="animated-bg"></div>
        <div style="text-align: center; padding: 20px 0;" class="fade-in">
            <h1 style="font-size: 48px;" class="neon-glow">📊 USER DASHBOARD</h1>
            <p style="font-size: 18px; color: #A0A0A0;">Welcome back, {user.full_name}!</p>
            <p style="font-size: 14px; color: #FF4B4B;">{user.department} Department</p>
        </div>
        """, unsafe_allow_html=True)

        # Quick Status Cards
        st.markdown("### 🎯 Your Quick Overview")
        col1, col2, col3, col4 = st.columns(4)

        # Get user-specific stats
        my_alerts = session.query(Alert).filter(
            Alert.user_id == user.id,
            Alert.status == 'active'
        ).count()

        total_mines = session.query(Mine).filter(Mine.status == 'active').count()

        with col1:
            st.metric("🏔️ Assigned Mines", total_mines)
        with col2:
            st.metric("🔔 My Alerts", my_alerts, 
                     f"+{my_alerts}" if my_alerts > 0 else "0")
        with col3:
            st.metric("✅ Tasks Today", 8, "+2")
        with col4:
            st.metric("📊 Reports", 12, "+3")

        st.markdown("---")

        # Main content tabs
        tabs = st.tabs([
            "🏠 Home",
            "🔔 My Alerts",
            "📊 Monitoring",
            "📈 Analytics",
            "⚙️ Settings"
        ])

        # TAB 1: Home
        with tabs[0]:
            col1, col2 = st.columns([2, 1])

            with col1:
                st.markdown("#### 📍 My Assigned Zones")

                # Get mines
                mines = session.query(Mine).limit(3).all()

                for mine in mines:
                    with st.expander(f"⛰️ {mine.name}", expanded=True):
                        col_a, col_b = st.columns([2, 1])

                        with col_a:
                            st.write(f"**Location:** {mine.location}")
                            st.write(f"**Type:** {mine.mine_type.title()}")
                            st.write(f"**Status:** {'🟢 Active' if mine.status == 'active' else '🔴 Inactive'}")

                            # Sensors count
                            sensor_count = session.query(Sensor).filter(
                                Sensor.mine_id == mine.id,
                                Sensor.status == 'active'
                            ).count()
                            st.write(f"**Active Sensors:** {sensor_count}")

                        with col_b:
                            # Mine alerts
                            mine_alerts = session.query(Alert).filter(
                                Alert.mine_id == mine.id,
                                Alert.status == 'active'
                            ).count()

                            if mine_alerts > 0:
                                st.error(f"⚠️ {mine_alerts} Active Alerts")
                            else:
                                st.success("✅ All Clear")

                            if st.button("View Details", key=f"view_{mine.id}"):
                                st.info("Opening mine details...")

            with col2:
                st.markdown("#### 🎯 Today's Tasks")

                tasks = [
                    {"task": "Check Zone A sensors", "status": "✅ Complete"},
                    {"task": "Review safety report", "status": "🔄 In Progress"},
                    {"task": "Update monitoring log", "status": "⏳ Pending"},
                    {"task": "Team meeting at 3 PM", "status": "⏳ Upcoming"},
                ]

                for task in tasks:
                    st.markdown(f"""
                    <div style="background: rgba(38, 39, 48, 0.6); padding: 10px; border-radius: 8px; margin-bottom: 10px; border-left: 3px solid #FF4B4B;">
                        <b>{task['task']}</b><br>
                        <small style="color: #A0A0A0;">{task['status']}</small>
                    </div>
                    """, unsafe_allow_html=True)

                st.markdown("---")

                st.markdown("#### 📅 Quick Stats")
                st.metric("Days Active", "156", "+1")
                st.metric("Alerts Resolved", "47", "+2 this week")

        # TAB 2: My Alerts
        with tabs[1]:
            st.markdown("### 🔔 My Alerts")

            # Filter options
            col1, col2, col3 = st.columns(3)
            with col1:
                severity_filter = st.selectbox(
                    "Severity",
                    ["All", "Critical", "High", "Medium", "Low"]
                )
            with col2:
                status_filter = st.selectbox(
                    "Status",
                    ["All", "Active", "Acknowledged", "Resolved"]
                )
            with col3:
                time_filter = st.selectbox(
                    "Time Period",
                    ["Today", "Last 7 Days", "Last 30 Days", "All Time"]
                )

            # Get alerts
            alerts_query = session.query(Alert).filter(Alert.user_id == user.id)

            if severity_filter != "All":
                alerts_query = alerts_query.filter(Alert.severity == severity_filter.lower())
            if status_filter != "All":
                alerts_query = alerts_query.filter(Alert.status == status_filter.lower())

            my_alerts_list = alerts_query.order_by(Alert.created_at.desc()).limit(20).all()

            if my_alerts_list:
                alert_data = []
                for alert in my_alerts_list:
                    mine = session.query(Mine).filter(Mine.id == alert.mine_id).first()

                    severity_emoji = {
                        'low': '🟢',
                        'medium': '🟡',
                        'high': '🟠',
                        'critical': '🔴'
                    }

                    alert_data.append({
                        'Severity': f"{severity_emoji.get(alert.severity, '⚪')} {alert.severity.upper()}",
                        'Type': alert.alert_type.upper(),
                        'Mine': mine.name if mine else 'Unknown',
                        'Zone': alert.zone or 'N/A',
                        'Message': alert.message[:50] + '...' if len(alert.message) > 50 else alert.message,
                        'Status': alert.status.upper(),
                        'Time': alert.created_at.strftime('%Y-%m-%d %H:%M')
                    })

                df_alerts = pd.DataFrame(alert_data)
                st.dataframe(df_alerts, use_container_width=True, height=400)

                col1, col2 = st.columns(2)
                with col1:
                    if st.button("✅ Acknowledge Selected", use_container_width=True):
                        st.success("Alerts acknowledged")
                with col2:
                    if st.button("📥 Export Alerts", use_container_width=True):
                        st.download_button(
                            "Download CSV",
                            df_alerts.to_csv(index=False),
                            "my_alerts.csv",
                            "text/csv"
                        )
            else:
                st.info("🎉 No alerts found. Everything looks good!")

        # TAB 3: Monitoring
        with tabs[2]:
            st.markdown("### 📊 Real-Time Monitoring")

            # Select mine to monitor
            mines = session.query(Mine).all()
            selected_mine = st.selectbox(
                "Select Mine to Monitor",
                [m.name for m in mines]
            )

            mine = [m for m in mines if m.name == selected_mine][0]

            st.markdown(f"#### Monitoring: {mine.name}")

            # Get sensors for this mine
            sensors = session.query(Sensor).filter(
                Sensor.mine_id == mine.id,
                Sensor.status == 'active'
            ).all()

            if sensors:
                # Group sensors by type
                sensor_groups = {}
                for sensor in sensors:
                    if sensor.sensor_type not in sensor_groups:
                        sensor_groups[sensor.sensor_type] = []
                    sensor_groups[sensor.sensor_type].append(sensor)

                # Display sensor readings
                for sensor_type, sensor_list in sensor_groups.items():
                    with st.expander(f"📡 {sensor_type.upper()} Sensors ({len(sensor_list)})", expanded=True):
                        cols = st.columns(min(len(sensor_list), 4))

                        for idx, sensor in enumerate(sensor_list[:4]):
                            with cols[idx]:
                                # Determine color based on threshold
                                value = sensor.last_reading or 0
                                if value > sensor.threshold_max:
                                    color = "#FF3366"
                                    status = "⚠️ HIGH"
                                elif value < sensor.threshold_min:
                                    color = "#FFB800"
                                    status = "⚠️ LOW"
                                else:
                                    color = "#00FF88"
                                    status = "✅ NORMAL"

                                st.markdown(f"""
                                <div style="background: rgba(38, 39, 48, 0.8); padding: 15px; border-radius: 10px; border: 2px solid {color};">
                                    <div style="font-size: 12px; color: #A0A0A0;">{sensor.zone}</div>
                                    <div style="font-size: 24px; font-weight: bold; color: {color};">{value:.1f}</div>
                                    <div style="font-size: 12px; color: #A0A0A0;">{sensor.unit}</div>
                                    <div style="font-size: 11px; margin-top: 5px;">{status}</div>
                                </div>
                                """, unsafe_allow_html=True)

                        # Trend chart for sensor type
                        if len(sensor_list) > 0:
                            st.markdown(f"**{sensor_type.upper()} Trend (Last 24 Hours)**")

                            # Generate mock trend data
                            hours = list(range(24))
                            base_value = (sensor_list[0].threshold_min + sensor_list[0].threshold_max) / 2
                            values = [base_value + random.uniform(-3, 3) for _ in hours]

                            fig = go.Figure()
                            fig.add_trace(go.Scatter(
                                x=hours,
                                y=values,
                                mode='lines+markers',
                                name=sensor_type.upper(),
                                line=dict(color='#FF4B4B', width=2),
                                marker=dict(size=6)
                            ))

                            # Add threshold lines
                            fig.add_hline(y=sensor_list[0].threshold_max, 
                                        line_dash="dash", line_color="#FF3366",
                                        annotation_text="Max Threshold")
                            fig.add_hline(y=sensor_list[0].threshold_min,
                                        line_dash="dash", line_color="#FFB800",
                                        annotation_text="Min Threshold")

                            fig.update_layout(
                                height=250,
                                xaxis_title="Hours Ago",
                                yaxis_title=f"Value ({sensor_list[0].unit})",
                                paper_bgcolor='rgba(0,0,0,0)',
                                plot_bgcolor='rgba(0,0,0,0)',
                                font=dict(color='#FAFAFA'),
                                xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                                yaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                                showlegend=False
                            )

                            st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No active sensors found for this mine")

        # TAB 4: Analytics
        with tabs[3]:
            st.markdown("### 📈 My Analytics")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("#### Alert Response Time")

                days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
                response_times = [45, 38, 52, 41, 35, 48, 42]

                fig = go.Figure(data=[go.Bar(
                    x=days,
                    y=response_times,
                    marker_color='#FF4B4B',
                    text=response_times,
                    textposition='auto'
                )])

                fig.update_layout(
                    title="Avg Response Time (minutes)",
                    height=300,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#FAFAFA'),
                    xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                    yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
                )

                st.plotly_chart(fig, use_container_width=True)

            with col2:
                st.markdown("#### Alerts by Severity")

                severity_counts = {
                    'Low': 12,
                    'Medium': 8,
                    'High': 5,
                    'Critical': 2
                }

                fig = go.Figure(data=[go.Pie(
                    labels=list(severity_counts.keys()),
                    values=list(severity_counts.values()),
                    hole=.4,
                    marker_colors=['#00FF88', '#FFB800', '#FF6B00', '#FF3366']
                )])

                fig.update_layout(
                    title="Alert Distribution",
                    height=300,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#FAFAFA'),
                    showlegend=True
                )

                st.plotly_chart(fig, use_container_width=True)

            # Performance metrics
            st.markdown("#### My Performance Metrics")
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric("Alerts Handled", "47", "+5 this month")
            with col2:
                st.metric("Avg Response", "42 min", "-8 min")
            with col3:
                st.metric("Resolution Rate", "94%", "+2%")
            with col4:
                st.metric("Safety Score", "A+", "")

        # TAB 5: Settings
        with tabs[4]:
            st.markdown("### ⚙️ My Settings")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("#### Profile Information")

                st.text_input("Full Name", value=user.full_name)
                st.text_input("Email", value=user.email)
                st.text_input("Phone", value=user.phone or "+91-XXXXXXXXXX")
                st.selectbox("Department", 
                           ["Safety", "Operations", "Engineering", "Management"],
                           index=["Safety", "Operations", "Engineering", "Management"].index(user.department) if user.department in ["Safety", "Operations", "Engineering", "Management"] else 0)

                if st.button("💾 Update Profile", use_container_width=True):
                    st.success("Profile updated successfully!")

            with col2:
                st.markdown("#### Notification Preferences")

                st.checkbox("Email Notifications", value=True)
                st.checkbox("SMS Alerts", value=True)
                st.checkbox("Push Notifications", value=False)
                st.checkbox("Daily Summary Report", value=True)

                st.selectbox("Alert Priority",
                           ["All Alerts", "High & Critical Only", "Critical Only"])

                if st.button("💾 Save Preferences", use_container_width=True):
                    st.success("Preferences saved!")

            st.markdown("---")

            st.markdown("#### Security")
            col1, col2 = st.columns(2)

            with col1:
                if st.button("🔑 Change Password", use_container_width=True):
                    st.info("Password change feature coming soon")

            with col2:
                if st.button("🔓 Two-Factor Auth", use_container_width=True):
                    st.info("2FA setup coming soon")

    finally:
        session.close()

if __name__ == "__main__":
    main()
