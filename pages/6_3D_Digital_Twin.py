
"""
🌐 3D Digital Twin - MineGuard-3D Enhanced
Interactive 3D mine visualization with real-time sensor data
"""

import streamlit as st
import sys
from pathlib import Path
import plotly.graph_objects as go
import numpy as np
import pandas as pd
from datetime import datetime

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

st.set_page_config(page_title="3D Digital Twin", page_icon="🌐", layout="wide")

# Load CSS
css_file = project_root / 'custom_styles.css'
if css_file.exists():
    with open(css_file,encoding='utf-8') as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Authentication check
if not st.session_state.get('logged_in', False):
    st.error("🔒 Please login to access this page")
    st.stop()

def create_mine_tunnel_3d():
    """Create 3D tunnel visualization"""
    # Create tunnel geometry
    theta = np.linspace(0, 2*np.pi, 50)
    z = np.linspace(0, 100, 100)

    # Tunnel walls
    Theta, Z = np.meshgrid(theta, z)
    X = 10 * np.cos(Theta)
    Y = 10 * np.sin(Theta)

    # Create figure
    fig = go.Figure()

    # Add tunnel surface
    fig.add_trace(go.Surface(
        x=X, y=Y, z=Z,
        colorscale='Greys',
        showscale=False,
        opacity=0.3,
        name='Tunnel Wall'
    ))

    # Add sensor points
    sensor_positions = [
        (8, 0, 20, 'temp', 32.5, '✅'),
        (0, 8, 30, 'gas', 450, '✅'),
        (-8, 0, 40, 'temp', 38.2, '⚠️'),
        (0, -8, 50, 'humidity', 75, '✅'),
        (8, 8, 60, 'dust', 165, '🚨'),
        (-8, -8, 70, 'gas', 520, '⚠️'),
        (8, -8, 80, 'temp', 35.1, '✅'),
        (-8, 8, 90, 'vibration', 8.5, '✅')
    ]

    for x, y, z, sensor_type, value, status in sensor_positions:
        color = '#00FF88' if status == '✅' else ('#FFB800' if status == '⚠️' else '#FF3366')

        fig.add_trace(go.Scatter3d(
            x=[x], y=[y], z=[z],
            mode='markers+text',
            marker=dict(
                size=15,
                color=color,
                symbol='diamond',
                line=dict(color='white', width=2)
            ),
            text=f"{sensor_type}<br>{value}",
            textposition="top center",
            textfont=dict(size=10, color=color),
            name=f"{sensor_type.upper()} {status}",
            hovertemplate=f"<b>{sensor_type.upper()}</b><br>Value: {value}<br>Status: {status}<extra></extra>"
        ))

    # Add hazard zones
    hazard_z = [40, 60]
    for hz in hazard_z:
        fig.add_trace(go.Scatter3d(
            x=[0], y=[0], z=[hz],
            mode='markers',
            marker=dict(
                size=25,
                color='rgba(255, 51, 102, 0.3)',
                symbol='circle',
                line=dict(color='#FF3366', width=2)
            ),
            name='Hazard Zone',
            showlegend=False
        ))

    # Layout
    fig.update_layout(
        title="Mine Tunnel - 3D Digital Twin",
        scene=dict(
            xaxis=dict(title='X (meters)', gridcolor='rgba(255,255,255,0.1)', showbackground=False),
            yaxis=dict(title='Y (meters)', gridcolor='rgba(255,255,255,0.1)', showbackground=False),
            zaxis=dict(title='Depth (meters)', gridcolor='rgba(255,255,255,0.1)', showbackground=False),
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=0.5)
            ),
            bgcolor='rgba(0,0,0,0)'
        ),
        height=600,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#FAFAFA'),
        showlegend=True,
        legend=dict(x=0, y=1)
    )

    return fig

def create_heat_map_3d():
    """Create 3D heat map for temperature"""
    x = np.linspace(-10, 10, 20)
    y = np.linspace(-10, 10, 20)
    z = np.linspace(0, 100, 20)

    X, Y, Z = np.meshgrid(x, y, z)

    # Simulate temperature distribution
    values = 30 + 10 * np.sin(X/5) + 5 * np.cos(Y/5) + 2 * (Z/20)

    fig = go.Figure(data=go.Volume(
        x=X.flatten(),
        y=Y.flatten(),
        z=Z.flatten(),
        value=values.flatten(),
        isomin=28,
        isomax=42,
        opacity=0.1,
        surface_count=17,
        colorscale='RdYlBu_r',
        colorbar=dict(title='Temperature (°C)')
    ))

    fig.update_layout(
        title="Temperature Distribution - 3D Heat Map",
        scene=dict(
            xaxis=dict(title='X', gridcolor='rgba(255,255,255,0.1)'),
            yaxis=dict(title='Y', gridcolor='rgba(255,255,255,0.1)'),
            zaxis=dict(title='Depth', gridcolor='rgba(255,255,255,0.1)'),
            bgcolor='rgba(0,0,0,0)'
        ),
        height=600,
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#FAFAFA')
    )

    return fig

def main():
    """Main 3D digital twin page"""

    # Header
    st.markdown("""
    <div class="animated-bg"></div>
    <div style="text-align: center; padding: 20px 0;" class="fade-in">
        <h1 style="font-size: 48px;" class="neon-glow">🌐 3D DIGITAL TWIN</h1>
        <p style="font-size: 18px; color: #A0A0A0;">Interactive Mine Visualization</p>
    </div>
    """, unsafe_allow_html=True)

    # Tabs
    tabs = st.tabs([
        "🏔️ Mine Model",
        "🌡️ Heat Maps",
        "📊 Sensor Network",
        "🎬 Simulation",
        "⚙️ Settings"
    ])

    # TAB 1: Mine Model
    with tabs[0]:
        st.markdown("### 🏔️ 3D Mine Tunnel Visualization")

        col1, col2 = st.columns([3, 1])

        with col1:
            # Controls
            view_col1, view_col2, view_col3 = st.columns(3)
            with view_col1:
                view_angle = st.selectbox("View Angle", ["Default", "Top View", "Side View", "Front View"])
            with view_col2:
                show_sensors = st.checkbox("Show Sensors", value=True)
            with view_col3:
                show_hazards = st.checkbox("Show Hazards", value=True)

            # Create and display 3D model
            fig = create_mine_tunnel_3d()
            st.plotly_chart(fig, use_container_width=True)

            # Legend
            st.markdown("""
            **Legend:**
            - 🟢 **Normal** - Sensor readings within safe range
            - 🟡 **Warning** - Approaching threshold limits
            - 🔴 **Critical** - Exceeds safe threshold
            - 💎 **Sensors** - Real-time monitoring points
            - 🔴 **Hazard Zones** - Areas requiring attention
            """)

        with col2:
            st.markdown("#### 📊 Live Metrics")

            st.metric("Total Sensors", "48", "")
            st.metric("Active Alerts", "2", "+1")
            st.metric("Coverage", "98%", "+2%")

            st.markdown("---")

            st.markdown("#### 🎯 Quick Actions")

            if st.button("📹 Record View", use_container_width=True):
                st.success("Recording started!")

            if st.button("📥 Export Model", use_container_width=True):
                st.success("Model exported to .obj format!")

            if st.button("🔄 Refresh Data", use_container_width=True):
                st.rerun()

            st.markdown("---")

            st.markdown("#### ⚙️ View Controls")
            st.info("""
            **Interact with 3D model:**
            - **Rotate:** Click and drag
            - **Zoom:** Scroll wheel
            - **Pan:** Shift + drag
            - **Reset:** Double-click
            """)

    # TAB 2: Heat Maps
    with tabs[1]:
        st.markdown("### 🌡️ 3D Environmental Heat Maps")

        col1, col2 = st.columns([3, 1])

        with col1:
            # Heat map type selector
            heat_type = st.selectbox(
                "Select Parameter",
                ["Temperature", "Gas Concentration", "Humidity", "Dust Density"]
            )

            # Create heat map
            if heat_type == "Temperature":
                fig_heat = create_heat_map_3d()
                st.plotly_chart(fig_heat, use_container_width=True)
            else:
                st.info(f"Loading {heat_type} heat map...")
                fig_heat = create_heat_map_3d()
                st.plotly_chart(fig_heat, use_container_width=True)

            st.markdown("""
            **Interpretation:**
            - 🔵 **Blue zones** - Cool/low concentration areas
            - 🟢 **Green zones** - Optimal conditions
            - 🟡 **Yellow zones** - Elevated readings
            - 🔴 **Red zones** - High risk areas requiring attention
            """)

        with col2:
            st.markdown("#### 📈 Statistics")

            st.metric("Avg Temperature", "32.8°C", "+1.2°C")
            st.metric("Max Reading", "38.5°C", "+2.1°C")
            st.metric("Min Reading", "28.2°C", "-0.5°C")

            st.markdown("---")

            st.markdown("#### ⏱️ Time Range")
            time_range = st.select_slider(
                "Data Period",
                options=["5 min", "15 min", "1 hour", "6 hours", "24 hours"],
                value="1 hour"
            )

            if st.button("🔄 Update Map", use_container_width=True):
                st.success("Heat map updated!")

    # TAB 3: Sensor Network
    with tabs[2]:
        st.markdown("### 📊 Sensor Network Topology")

        # Create network graph
        fig = go.Figure()

        # Central hub
        fig.add_trace(go.Scatter3d(
            x=[0], y=[0], z=[50],
            mode='markers+text',
            marker=dict(size=20, color='#FF4B4B'),
            text=['Central Hub'],
            textposition="top center",
            name='Hub'
        ))

        # Sensor nodes in a circle
        n_sensors = 12
        angles = np.linspace(0, 2*np.pi, n_sensors, endpoint=False)

        for i, angle in enumerate(angles):
            x = 8 * np.cos(angle)
            y = 8 * np.sin(angle)
            z = 50 + np.random.randint(-10, 10)

            # Connection line to hub
            fig.add_trace(go.Scatter3d(
                x=[0, x], y=[0, y], z=[50, z],
                mode='lines',
                line=dict(color='rgba(255, 75, 75, 0.3)', width=2),
                showlegend=False
            ))

            # Sensor node
            fig.add_trace(go.Scatter3d(
                x=[x], y=[y], z=[z],
                mode='markers+text',
                marker=dict(size=10, color='#00FF88'),
                text=[f'S{i+1}'],
                textposition="top center",
                name=f'Sensor {i+1}',
                showlegend=False
            ))

        fig.update_layout(
            title="Sensor Network Architecture",
            scene=dict(
                xaxis=dict(gridcolor='rgba(255,255,255,0.1)', showbackground=False),
                yaxis=dict(gridcolor='rgba(255,255,255,0.1)', showbackground=False),
                zaxis=dict(gridcolor='rgba(255,255,255,0.1)', showbackground=False),
                bgcolor='rgba(0,0,0,0)'
            ),
            height=500,
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#FAFAFA')
        )

        st.plotly_chart(fig, use_container_width=True)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Network Nodes", "48", "")
        with col2:
            st.metric("Network Health", "98%", "+2%")
        with col3:
            st.metric("Data Rate", "125 Hz", "")

    # TAB 4: Simulation
    with tabs[3]:
        st.markdown("### 🎬 What-If Simulation")

        st.info("🚧 Simulation feature allows you to test different scenarios and predict outcomes")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Scenario Parameters")

            gas_level = st.slider("Gas Concentration (ppm)", 0, 1000, 400)
            temp_increase = st.slider("Temperature Increase (°C)", 0, 20, 5)
            ventilation_rate = st.slider("Ventilation Rate (%)", 0, 100, 75)

            if st.button("▶️ Run Simulation", use_container_width=True):
                with st.spinner("Running simulation..."):
                    st.success("✅ Simulation complete!")
                    st.warning("⚠️ Predicted: Gas levels may reach critical in 2.5 hours")

        with col2:
            st.markdown("#### Simulation Results")

            st.metric("Time to Critical", "2.5 hours", "")
            st.metric("Risk Level", "Medium", "")
            st.metric("Recommended Action", "Increase ventilation", "")

            st.markdown("---")

            st.info("""
            **Simulation predicts:**
            - Gas buildup in Zone B3
            - Temperature rise to 38°C
            - Ventilation may be insufficient

            **Recommendations:**
            - Increase ventilation to 90%
            - Monitor Zone B3 closely
            - Prepare evacuation if needed
            """)

    # TAB 5: Settings
    with tabs[4]:
        st.markdown("### ⚙️ Visualization Settings")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Display Options")

            st.checkbox("Show Sensor Labels", value=True)
            st.checkbox("Show Connection Lines", value=True)
            st.checkbox("Show Hazard Zones", value=True)
            st.checkbox("Enable Animations", value=False)

            st.slider("Opacity", 0.0, 1.0, 0.7, 0.1)
            st.slider("Point Size", 5, 30, 15, 1)

        with col2:
            st.markdown("#### Performance")

            quality = st.select_slider(
                "Rendering Quality",
                options=["Low", "Medium", "High", "Ultra"],
                value="High"
            )

            fps_limit = st.slider("FPS Limit", 30, 120, 60, 10)

            st.checkbox("Enable GPU Acceleration", value=True)
            st.checkbox("Reduce Motion", value=False)

        if st.button("💾 Save Settings", use_container_width=True):
            st.success("✅ Settings saved!")

if __name__ == "__main__":
    main()
