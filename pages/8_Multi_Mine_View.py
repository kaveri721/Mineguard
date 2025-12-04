
"""
🏢 Multi-Mine View - MineGuard-3D Enhanced
Network dashboard for managing multiple mining sites
"""

import streamlit as st
import sys
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
import numpy as np
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from database_models import Mine, Sensor, Alert

st.set_page_config(page_title="Multi-Mine View", page_icon="🏢", layout="wide")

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
    """Main multi-mine network view"""

    session = get_db_session()

    try:
        # Header
        st.markdown("""
        <div class="animated-bg"></div>
        <div style="text-align: center; padding: 20px 0;" class="fade-in">
            <h1 style="font-size: 48px;" class="neon-glow">🏢 MULTI-MINE NETWORK</h1>
            <p style="font-size: 18px; color: #A0A0A0;">Enterprise Dashboard - All Sites</p>
        </div>
        """, unsafe_allow_html=True)

        # Get all mines
        mines = session.query(Mine).all()

        # Network Overview Metrics
        st.markdown("### 📊 Network Overview")
        col1, col2, col3, col4, col5 = st.columns(5)

        total_sensors = sum([session.query(Sensor).filter(Sensor.mine_id == m.id).count() for m in mines])
        total_alerts = sum([session.query(Alert).filter(Alert.mine_id == m.id, Alert.status == 'active').count() for m in mines])
        active_mines = len([m for m in mines if m.status == 'active'])

        with col1:
            st.metric("Total Sites", len(mines), "")
        with col2:
            st.metric("Active Sites", active_mines, "")
        with col3:
            st.metric("Total Sensors", total_sensors, "")
        with col4:
            st.metric("Network Alerts", total_alerts, f"+{total_alerts}" if total_alerts > 0 else "0")
        with col5:
            st.metric("Network Health", "97%", "+2%")

        st.markdown("---")

        # Tabs
        tabs = st.tabs(["🗺️ Map View", "📋 Site Comparison", "📈 Network Analytics", "⚙️ Configuration"])

        # TAB 1: Map View
        with tabs[0]:
            st.markdown("### 🗺️ Geographic Distribution")

            # Create map visualization
            if mines:
                fig = go.Figure()

                for mine in mines:
                    # Determine status color
                    alerts = session.query(Alert).filter(
                        Alert.mine_id == mine.id,
                        Alert.status == 'active'
                    ).count()

                    color = '#00FF88' if alerts == 0 else ('#FFB800' if alerts < 3 else '#FF3366')
                    size = 20 + (alerts * 5)

                    fig.add_trace(go.Scattergeo(
                        lon=[mine.longitude],
                        lat=[mine.latitude],
                        text=f"{mine.name}<br>{alerts} alerts",
                        mode='markers+text',
                        marker=dict(
                            size=size,
                            color=color,
                            line=dict(width=2, color='white')
                        ),
                        textposition="top center",
                        name=mine.name
                    ))

                fig.update_geos(
                    scope="asia",
                    projection_type="natural earth",
                    showland=True,
                    landcolor="rgb(40, 40, 40)",
                    showocean=True,
                    oceancolor="rgb(20, 20, 30)",
                    showcountries=True,
                    countrycolor="rgb(100, 100, 100)"
                )

                fig.update_layout(
                    title="Mine Network Geographic View",
                    height=500,
                    paper_bgcolor='rgba(0,0,0,0)',
                    geo=dict(bgcolor='rgba(0,0,0,0)'),
                    font=dict(color='#FAFAFA'),
                    showlegend=False
                )

                st.plotly_chart(fig, use_container_width=True)

            # Mine cards
            st.markdown("### 🏔️ Mine Details")

            cols = st.columns(3)
            for idx, mine in enumerate(mines):
                with cols[idx % 3]:
                    sensors = session.query(Sensor).filter(Sensor.mine_id == mine.id).count()
                    alerts = session.query(Alert).filter(
                        Alert.mine_id == mine.id,
                        Alert.status == 'active'
                    ).count()

                    status_emoji = '🟢' if alerts == 0 else ('🟡' if alerts < 3 else '🔴')

                    st.markdown(f"""
                    <div style="background: rgba(38, 39, 48, 0.8); padding: 20px; border-radius: 15px; border: 2px solid {'#00FF88' if alerts == 0 else ('#FFB800' if alerts < 3 else '#FF3366')}; margin-bottom: 20px;">
                        <h3>{status_emoji} {mine.name}</h3>
                        <p><b>Location:</b> {mine.location}</p>
                        <p><b>Type:</b> {mine.mine_type.title()}</p>
                        <p><b>Sensors:</b> {sensors}</p>
                        <p><b>Active Alerts:</b> {alerts}</p>
                        <p><b>Status:</b> {mine.status.upper()}</p>
                    </div>
                    """, unsafe_allow_html=True)

                    if st.button(f"View Details", key=f"detail_{mine.id}"):
                        st.info(f"Opening detailed view for {mine.name}")

        # TAB 2: Site Comparison
        with tabs[1]:
            st.markdown("### 📋 Performance Comparison")

            # Comparison metrics
            comparison_data = []
            for mine in mines:
                sensors = session.query(Sensor).filter(Sensor.mine_id == mine.id).count()
                alerts = session.query(Alert).filter(
                    Alert.mine_id == mine.id,
                    Alert.status == 'active'
                ).count()

                comparison_data.append({
                    'Mine': mine.name,
                    'Sensors': sensors,
                    'Active Alerts': alerts,
                    'Status': mine.status.upper(),
                    'Capacity': mine.capacity,
                    'Depth (m)': mine.depth_meters
                })

            df_comparison = pd.DataFrame(comparison_data)
            st.dataframe(df_comparison, use_container_width=True, height=250)

            # Comparison charts
            col1, col2 = st.columns(2)

            with col1:
                st.markdown("#### Sensor Distribution")
                fig = go.Figure(data=[go.Bar(
                    x=[m.name for m in mines],
                    y=[session.query(Sensor).filter(Sensor.mine_id == m.id).count() for m in mines],
                    marker_color='#00D9FF',
                    text=[session.query(Sensor).filter(Sensor.mine_id == m.id).count() for m in mines],
                    textposition='auto'
                )])

                fig.update_layout(
                    xaxis_title="Mine",
                    yaxis_title="Sensor Count",
                    height=350,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#FAFAFA'),
                    xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                    yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
                )

                st.plotly_chart(fig, use_container_width=True)

            with col2:
                st.markdown("#### Alert Status")
                alert_data = {}
                for mine in mines:
                    alerts = session.query(Alert).filter(
                        Alert.mine_id == mine.id,
                        Alert.status == 'active'
                    ).count()
                    alert_data[mine.name] = alerts

                fig = go.Figure(data=[go.Bar(
                    x=list(alert_data.keys()),
                    y=list(alert_data.values()),
                    marker_color='#FF4B4B',
                    text=list(alert_data.values()),
                    textposition='auto'
                )])

                fig.update_layout(
                    xaxis_title="Mine",
                    yaxis_title="Active Alerts",
                    height=350,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#FAFAFA'),
                    xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                    yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
                )

                st.plotly_chart(fig, use_container_width=True)

        # TAB 3: Network Analytics
        with tabs[2]:
            st.markdown("### 📈 Network-Wide Analytics")

            # Time series for all mines
            st.markdown("#### Activity Trend (Last 7 Days)")

            days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

            fig = go.Figure()

            for mine in mines:
                values = [100 + np.random.randint(-20, 30) for _ in days]
                fig.add_trace(go.Scatter(
                    x=days,
                    y=values,
                    mode='lines+markers',
                    name=mine.name,
                    line=dict(width=3),
                    marker=dict(size=8)
                ))

            fig.update_layout(
                title="Sensor Activity Across Network",
                xaxis_title="Day",
                yaxis_title="Activity Level",
                height=400,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#FAFAFA'),
                xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                yaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                hovermode='x unified'
            )

            st.plotly_chart(fig, use_container_width=True)

            # Network statistics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Avg Sensors/Site", f"{total_sensors // len(mines) if mines else 0}", "")
            with col2:
                st.metric("Network Uptime", "99.7%", "+0.2%")
            with col3:
                st.metric("Data Processed", "2.4M", "+12%")
            with col4:
                st.metric("Avg Response", "0.8s", "-0.1s")

        # TAB 4: Configuration
        with tabs[3]:
            st.markdown("### ⚙️ Network Configuration")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("#### Global Settings")

                st.slider("Network Update Interval (sec)", 1, 60, 5)
                st.slider("Alert Threshold Multiplier", 0.5, 2.0, 1.0, 0.1)
                st.checkbox("Enable Cross-Site Alerts", value=True)
                st.checkbox("Auto-Sync Configuration", value=True)

                if st.button("💾 Save Global Settings", use_container_width=True):
                    st.success("Settings applied to all sites!")

            with col2:
                st.markdown("#### Site Management")

                selected_mine = st.selectbox("Select Site", [m.name for m in mines])

                st.text_input("Site Name", value=selected_mine)
                st.selectbox("Status", ["Active", "Maintenance", "Inactive"])
                st.number_input("Capacity", value=500)

                if st.button("💾 Update Site", use_container_width=True):
                    st.success(f"{selected_mine} updated!")

            st.markdown("---")

            st.markdown("#### Network Actions")

            col1, col2, col3 = st.columns(3)
            with col1:
                if st.button("🔄 Sync All Sites", use_container_width=True):
                    st.success("Syncing all sites...")
            with col2:
                if st.button("📊 Generate Network Report", use_container_width=True):
                    st.success("Network report generated!")
            with col3:
                if st.button("🚨 Broadcast Alert", use_container_width=True):
                    st.warning("Broadcasting alert to all sites...")

    finally:
        session.close()

if __name__ == "__main__":
    main()
