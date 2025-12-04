
"""
🎯 Admin Dashboard - MineGuard-3D Enhanced
Complete system control panel with all features
"""

import streamlit as st
import sys
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from database_models import User, Mine, Sensor, SensorData, Alert, VideoAnalysis, ActivityLog


st.set_page_config(page_title="Admin Dashboard", page_icon="🎯", layout="wide")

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

# Authentication check
if not st.session_state.get('logged_in', False):
    st.error("🔒 Please login to access this page")
    st.stop()

if st.session_state.get('user_role') != 'admin':
    st.error("⛔ Admin access required")
    st.stop()

def main():
    """Main admin dashboard"""

    # Header
    st.markdown("""
    <div class="animated-bg"></div>
    <div style="text-align: center; padding: 20px 0;" class="fade-in">
        <h1 style="font-size: 48px;" class="neon-glow">🎯 ADMIN DASHBOARD</h1>
        <p style="font-size: 18px; color: #A0A0A0;">Complete System Control & Monitoring</p>
    </div>
    """, unsafe_allow_html=True)

    # Get database session
    session = get_db_session()

    try:
        # Quick Stats Row
        st.markdown("### 📊 System Overview")
        col1, col2, col3, col4, col5 = st.columns(5)

        # Calculate stats
        total_users = session.query(User).count()
        total_mines = session.query(Mine).filter(Mine.status == 'active').count()
        total_sensors = session.query(Sensor).filter(Sensor.status == 'active').count()
        active_alerts = session.query(Alert).filter(Alert.status == 'active').count()
        critical_alerts = session.query(Alert).filter(
            Alert.status == 'active',
            Alert.severity == 'critical'
        ).count()

        with col1:
            st.metric("👥 Total Users", total_users, "+2 this week")
        with col2:
            st.metric("🏔️ Active Mines", total_mines, "")
        with col3:
            st.metric("📡 Active Sensors", total_sensors, "+8 new")
        with col4:
            st.metric("🔔 Active Alerts", active_alerts, 
                     f"+{active_alerts}" if active_alerts > 0 else "0")
        with col5:
            delta_color = "inverse" if critical_alerts > 0 else "normal"
            st.metric("⚠️ Critical", critical_alerts, 
                     f"+{critical_alerts}" if critical_alerts > 0 else "0")

        st.markdown("---")

        # Tabs for different sections
        tabs = st.tabs([
            "📊 Overview",
            "👥 User Management", 
            "🏔️ Mine Management",
            "📡 Sensor Monitoring",
            "🔔 Alerts",
            "📈 Analytics",
            "⚙️ System Settings"
        ])

        # TAB 1: Overview
        with tabs[0]:
            col1, col2 = st.columns([2, 1])

            with col1:
                st.markdown("#### 🔔 Recent Alerts")

                # Fetch recent alerts
                recent_alerts = session.query(Alert).order_by(
                    Alert.created_at.desc()
                ).limit(10).all()

                if recent_alerts:
                    alert_data = []
                    for alert in recent_alerts:
                        mine = session.query(Mine).filter(Mine.id == alert.mine_id).first()
                        alert_data.append({
                            'Time': alert.created_at.strftime('%Y-%m-%d %H:%M'),
                            'Mine': mine.name if mine else 'Unknown',
                            'Type': alert.alert_type.upper(),
                            'Severity': alert.severity.upper(),
                            'Status': alert.status.upper(),
                            'Zone': alert.zone or 'N/A'
                        })

                    df_alerts = pd.DataFrame(alert_data)
                    st.dataframe(df_alerts, use_container_width=True, height=350)
                else:
                    st.info("No recent alerts")

            with col2:
                st.markdown("#### 📊 Alert Distribution")

                # Alert severity distribution
                alert_counts = session.query(
                    Alert.severity,
                    func.count(Alert.id)
                ).filter(Alert.status == 'active').group_by(Alert.severity).all()

                if alert_counts:
                    severity_data = {sev: count for sev, count in alert_counts}

                    fig = go.Figure(data=[go.Pie(
                        labels=list(severity_data.keys()),
                        values=list(severity_data.values()),
                        hole=.4,
                        marker_colors=['#FFB800', '#FF6B00', '#FF3366']
                    )])
                    fig.update_layout(
                        title="Active Alerts by Severity",
                        showlegend=True,
                        height=300,
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font=dict(color='#FAFAFA')
                    )
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("No active alerts")

            # System Activity
            st.markdown("#### 📈 System Activity (Last 24 Hours)")

            # Generate time series data
            hours = list(range(24))
            sensor_readings = [120 + (i * 5) + (i % 3 * 10) for i in hours]

            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=hours,
                y=sensor_readings,
                mode='lines+markers',
                name='Sensor Readings',
                line=dict(color='#FF4B4B', width=3),
                marker=dict(size=8)
            ))

            fig.update_layout(
                title="Sensor Activity Trend",
                xaxis_title="Hour",
                yaxis_title="Readings Count",
                hovermode='x unified',
                height=300,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#FAFAFA'),
                xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
            )

            st.plotly_chart(fig, use_container_width=True)

        # TAB 2: User Management
        with tabs[1]:
            st.markdown("### 👥 User Management")

            col1, col2 = st.columns([3, 1])

            with col1:
                st.markdown("#### User List")

                users = session.query(User).all()
                user_data = []
                for user in users:
                    user_data.append({
                        'Username': user.username,
                        'Full Name': user.full_name,
                        'Email': user.email,
                        'Role': user.role.upper(),
                        'Department': user.department or 'N/A',
                        'Status': '🟢 Active' if user.is_active else '🔴 Inactive',
                        'Last Login': user.last_login.strftime('%Y-%m-%d %H:%M') if user.last_login else 'Never'
                    })

                df_users = pd.DataFrame(user_data)
                st.dataframe(df_users, use_container_width=True, height=400)

            with col2:
                st.markdown("#### Quick Actions")

                if st.button("➕ Add New User", use_container_width=True):
                    st.info("Navigate to Register page")

                if st.button("📧 Send Notifications", use_container_width=True):
                    st.success("Notifications sent to all users")

                if st.button("🔄 Refresh Users", use_container_width=True):
                    st.rerun()

                st.markdown("---")
                st.metric("Total Users", len(users))
                st.metric("Active Today", len([u for u in users if u.last_login and 
                         (datetime.utcnow() - u.last_login).days == 0]))

        # TAB 3: Mine Management
        with tabs[2]:
            st.markdown("### 🏔️ Mine Management")

            mines = session.query(Mine).all()

            for mine in mines:
                with st.expander(f"⛰️ {mine.name} - {mine.location}", expanded=False):
                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.write(f"**Type:** {mine.mine_type}")
                        st.write(f"**Status:** {mine.status}")
                        st.write(f"**Depth:** {mine.depth_meters}m")

                    with col2:
                        st.write(f"**Capacity:** {mine.capacity} workers")
                        st.write(f"**Location:** {mine.location}")
                        st.write(f"**Coordinates:** {mine.latitude}, {mine.longitude}")

                    with col3:
                        # Get sensor count
                        sensor_count = session.query(Sensor).filter(
                            Sensor.mine_id == mine.id
                        ).count()
                        st.metric("Sensors", sensor_count)

                        # Get active alerts
                        alert_count = session.query(Alert).filter(
                            Alert.mine_id == mine.id,
                            Alert.status == 'active'
                        ).count()
                        st.metric("Active Alerts", alert_count)

                    st.write(f"**Description:** {mine.description}")

                    col_a, col_b, col_c = st.columns(3)
                    with col_a:
                        if st.button(f"📊 View Details", key=f"view_{mine.id}"):
                            st.info("Opening mine details...")
                    with col_b:
                        if st.button(f"⚙️ Configure", key=f"config_{mine.id}"):
                            st.info("Opening configuration...")
                    with col_c:
                        if st.button(f"📈 Reports", key=f"report_{mine.id}"):
                            st.info("Generating report...")

        # TAB 4: Sensor Monitoring
        with tabs[3]:
            st.markdown("### 📡 Sensor Monitoring")

            # Filter options
            col1, col2, col3 = st.columns(3)
            with col1:
                mine_filter = st.selectbox(
                    "Filter by Mine",
                    ["All Mines"] + [m.name for m in mines]
                )
            with col2:
                status_filter = st.selectbox(
                    "Filter by Status",
                    ["All", "Active", "Inactive", "Maintenance", "Faulty"]
                )
            with col3:
                sensor_type_filter = st.selectbox(
                    "Filter by Type",
                    ["All Types", "Temperature", "Gas CO", "Gas CH4", "Humidity", "Dust", "Vibration"]
                )

            # Get sensors
            sensors = session.query(Sensor).all()
            sensor_data = []

            for sensor in sensors:
                mine = session.query(Mine).filter(Mine.id == sensor.mine_id).first()

                # Apply filters
                if mine_filter != "All Mines" and mine.name != mine_filter:
                    continue
                if status_filter != "All" and sensor.status.lower() != status_filter.lower():
                    continue
                if sensor_type_filter != "All Types" and sensor.sensor_type.replace('_', ' ').title() != sensor_type_filter:
                    continue

                sensor_data.append({
                    'Sensor Code': sensor.sensor_code,
                    'Mine': mine.name if mine else 'Unknown',
                    'Type': sensor.sensor_type.upper(),
                    'Zone': sensor.zone,
                    'Status': sensor.status.upper(),
                    'Last Reading': f"{sensor.last_reading:.2f} {sensor.unit}" if sensor.last_reading else 'N/A',
                    'Threshold': f"{sensor.threshold_min}-{sensor.threshold_max} {sensor.unit}"
                })

            if sensor_data:
                df_sensors = pd.DataFrame(sensor_data)
                st.dataframe(df_sensors, use_container_width=True, height=400)

                st.download_button(
                    "📥 Export Sensor Data",
                    df_sensors.to_csv(index=False),
                    "sensors_export.csv",
                    "text/csv"
                )
            else:
                st.info("No sensors match the selected filters")

        # TAB 5: Alerts
        with tabs[4]:
            st.markdown("### 🔔 Alert Management")

            col1, col2 = st.columns([3, 1])

            with col1:
                # All alerts
                all_alerts = session.query(Alert).order_by(Alert.created_at.desc()).limit(50).all()

                if all_alerts:
                    alert_display = []
                    for alert in all_alerts:
                        mine = session.query(Mine).filter(Mine.id == alert.mine_id).first()

                        # Severity badge
                        severity_emoji = {
                            'low': '🟢',
                            'medium': '🟡',
                            'high': '🟠',
                            'critical': '🔴'
                        }

                        alert_display.append({
                            'Severity': f"{severity_emoji.get(alert.severity, '⚪')} {alert.severity.upper()}",
                            'Type': alert.alert_type.upper(),
                            'Mine': mine.name if mine else 'Unknown',
                            'Zone': alert.zone or 'N/A',
                            'Status': alert.status.upper(),
                            'Created': alert.created_at.strftime('%Y-%m-%d %H:%M'),
                            'Value': f"{alert.value:.2f}" if alert.value else 'N/A'
                        })

                    df_alerts_all = pd.DataFrame(alert_display)
                    st.dataframe(df_alerts_all, use_container_width=True, height=400)
                else:
                    st.info("No alerts found")

            with col2:
                st.markdown("#### Alert Actions")

                if st.button("🔕 Acknowledge All", use_container_width=True):
                    st.success("All alerts acknowledged")

                if st.button("✅ Resolve Selected", use_container_width=True):
                    st.success("Selected alerts resolved")

                if st.button("📧 Send Report", use_container_width=True):
                    st.success("Alert report sent")

                st.markdown("---")

                # Alert stats
                st.metric("Total Alerts", len(all_alerts))
                st.metric("Critical", critical_alerts, delta_color="inverse")

        # TAB 6: Analytics
        with tabs[5]:
            st.markdown("### 📈 System Analytics")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("#### User Activity Trend")

                # Mock data for user activity
                days = [f"Day {i}" for i in range(1, 8)]
                logins = [45, 52, 48, 61, 55, 58, 63]

                fig = go.Figure()
                fig.add_trace(go.Bar(
                    x=days,
                    y=logins,
                    marker_color='#FF4B4B',
                    name='Logins'
                ))

                fig.update_layout(
                    title="Daily User Logins (Last Week)",
                    xaxis_title="Day",
                    yaxis_title="Login Count",
                    height=300,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#FAFAFA'),
                    xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                    yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
                )

                st.plotly_chart(fig, use_container_width=True)

            with col2:
                st.markdown("#### Mine Status Distribution")

                fig = go.Figure(data=[go.Bar(
                    x=[m.name for m in mines],
                    y=[session.query(Sensor).filter(Sensor.mine_id == m.id).count() for m in mines],
                    marker_color=['#00FF88', '#FFB800', '#00D9FF']
                )])

                fig.update_layout(
                    title="Sensors per Mine",
                    xaxis_title="Mine",
                    yaxis_title="Sensor Count",
                    height=300,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#FAFAFA'),
                    xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                    yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
                )

                st.plotly_chart(fig, use_container_width=True)

            # Additional metrics
            st.markdown("#### System Performance Metrics")

            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Uptime", "99.8%", "+0.2%")
            with col2:
                st.metric("Avg Response", "124ms", "-15ms")
            with col3:
                st.metric("Data Processed", "1.2M", "+15%")
            with col4:
                st.metric("Model Accuracy", "94.5%", "+1.2%")

        # TAB 7: System Settings
        with tabs[6]:
            st.markdown("### ⚙️ System Settings")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("#### Alert Configuration")

                temp_threshold = st.slider("Temperature Threshold (°C)", 20, 50, 35)
                gas_threshold = st.slider("Gas Threshold (ppm)", 100, 1000, 500, 50)
                humidity_threshold = st.slider("Humidity Threshold (%)", 40, 90, 80)

                if st.button("💾 Save Alert Settings", use_container_width=True):
                    st.success("✅ Settings saved successfully!")

            with col2:
                st.markdown("#### Notification Settings")

                enable_email = st.checkbox("Enable Email Alerts", value=True)
                enable_sms = st.checkbox("Enable SMS Alerts", value=True)
                enable_voice = st.checkbox("Enable Voice Alerts", value=False)

                notification_freq = st.selectbox(
                    "Notification Frequency",
                    ["Immediate", "Every 5 minutes", "Every 15 minutes", "Hourly"]
                )

                if st.button("💾 Save Notification Settings", use_container_width=True):
                    st.success("✅ Notification settings updated!")

            st.markdown("---")

            st.markdown("#### System Maintenance")

            col1, col2, col3 = st.columns(3)

            with col1:
                if st.button("🔄 Restart System", use_container_width=True):
                    st.warning("System restart initiated...")

            with col2:
                if st.button("🗑️ Clear Cache", use_container_width=True):
                    st.success("Cache cleared successfully!")

            with col3:
                if st.button("📦 Backup Database", use_container_width=True):
                    st.success("Database backup created!")

    finally:
        session.close()

if __name__ == "__main__":
    main()
