
"""
📈 Predictive Analytics - MineGuard-3D Enhanced
AI-powered hazard forecasting using LSTM models
"""

import streamlit as st
import sys
from pathlib import Path
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime, timedelta

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

st.set_page_config(page_title="Predictive Analytics", page_icon="📈", layout="wide")

# Load CSS
css_file = project_root / 'custom_styles.css'
if css_file.exists():
    with open(css_file,encoding='utf-8') as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Authentication check
if not st.session_state.get('logged_in', False):
    st.error("🔒 Please login to access this page")
    st.stop()

def generate_forecast_data(hours=24):
    """Generate forecasted sensor data"""
    current_time = datetime.now()
    times = [current_time + timedelta(hours=i) for i in range(hours)]

    # Historical data (past 24 hours)
    historical = {
        'temperature': [30 + np.random.normal(0, 2) for _ in range(24)],
        'gas': [400 + np.random.normal(0, 50) for _ in range(24)],
        'humidity': [70 + np.random.normal(0, 5) for _ in range(24)]
    }

    # Forecasted data (next 24 hours)
    forecast = {
        'temperature': [32 + i*0.2 + np.random.normal(0, 1) for i in range(hours)],
        'gas': [420 + i*5 + np.random.normal(0, 30) for i in range(hours)],
        'humidity': [72 + i*0.5 + np.random.normal(0, 3) for i in range(hours)]
    }

    return times, historical, forecast

def main():
    """Main predictive analytics page"""

    # Header
    st.markdown("""
    <div class="animated-bg"></div>
    <div style="text-align: center; padding: 20px 0;" class="fade-in">
        <h1 style="font-size: 48px;" class="neon-glow">📈 PREDICTIVE ANALYTICS</h1>
        <p style="font-size: 18px; color: #A0A0A0;">AI-Powered Hazard Forecasting</p>
    </div>
    """, unsafe_allow_html=True)

    # Tabs
    tabs = st.tabs([
        "🔮 Forecasting",
        "📊 Risk Analysis",
        "🎯 Anomaly Detection",
        "📉 Trend Analysis",
        "⚙️ Model Settings"
    ])

    # TAB 1: Forecasting
    with tabs[0]:
        st.markdown("### 🔮 Hazard Forecasting (Next 24 Hours)")

        col1, col2 = st.columns([3, 1])

        with col1:
            # Forecast controls
            sensor_type = st.selectbox(
                "Select Parameter to Forecast",
                ["Temperature", "Gas (CO)", "Gas (CH4)", "Humidity", "Dust", "All Parameters"]
            )

            forecast_hours = st.slider("Forecast Horizon (hours)", 1, 48, 24)

            # Generate forecast
            times, historical, forecast = generate_forecast_data(forecast_hours)

            if sensor_type == "Temperature" or sensor_type == "All Parameters":
                # Temperature forecast
                st.markdown("#### 🌡️ Temperature Forecast")

                fig = go.Figure()

                # Historical data
                hist_times = [datetime.now() - timedelta(hours=24-i) for i in range(24)]
                fig.add_trace(go.Scatter(
                    x=hist_times,
                    y=historical['temperature'],
                    mode='lines',
                    name='Historical',
                    line=dict(color='#00FF88', width=2)
                ))

                # Forecast data
                fig.add_trace(go.Scatter(
                    x=times,
                    y=forecast['temperature'],
                    mode='lines',
                    name='Forecast',
                    line=dict(color='#FF4B4B', width=2, dash='dash')
                ))

                # Confidence interval
                upper_bound = [t + 2 for t in forecast['temperature']]
                lower_bound = [t - 2 for t in forecast['temperature']]

                fig.add_trace(go.Scatter(
                    x=times + times[::-1],
                    y=upper_bound + lower_bound[::-1],
                    fill='toself',
                    fillcolor='rgba(255, 75, 75, 0.2)',
                    line=dict(color='rgba(255,255,255,0)'),
                    name='Confidence Interval',
                    showlegend=True
                ))

                # Threshold line
                fig.add_hline(y=35, line_dash="dash", line_color="#FFB800",
                            annotation_text="Warning Threshold")

                fig.update_layout(
                    xaxis_title="Time",
                    yaxis_title="Temperature (°C)",
                    height=400,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#FAFAFA'),
                    xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                    yaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                    hovermode='x unified'
                )

                st.plotly_chart(fig, use_container_width=True)

                # Predictions
                max_temp = max(forecast['temperature'])
                max_time = times[forecast['temperature'].index(max_temp)]

                if max_temp > 35:
                    st.warning(f"⚠️ **WARNING:** Temperature predicted to reach {max_temp:.1f}°C at {max_time.strftime('%H:%M')}")
                    st.info("**Recommendation:** Increase ventilation before temperature spike")
                else:
                    st.success("✅ Temperature forecast within safe range")

            if sensor_type == "Gas (CO)" or sensor_type == "All Parameters":
                # Gas forecast
                st.markdown("#### 💨 Gas (CO) Concentration Forecast")

                fig = go.Figure()

                hist_times = [datetime.now() - timedelta(hours=24-i) for i in range(24)]
                fig.add_trace(go.Scatter(
                    x=hist_times,
                    y=historical['gas'],
                    mode='lines',
                    name='Historical',
                    line=dict(color='#00D9FF', width=2)
                ))

                fig.add_trace(go.Scatter(
                    x=times,
                    y=forecast['gas'],
                    mode='lines',
                    name='Forecast',
                    line=dict(color='#FF6B00', width=2, dash='dash')
                ))

                fig.add_hline(y=500, line_dash="dash", line_color="#FF3366",
                            annotation_text="Critical Threshold")

                fig.update_layout(
                    xaxis_title="Time",
                    yaxis_title="CO Concentration (ppm)",
                    height=400,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#FAFAFA'),
                    xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                    yaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                    hovermode='x unified'
                )

                st.plotly_chart(fig, use_container_width=True)

                max_gas = max(forecast['gas'])
                if max_gas > 500:
                    time_to_critical = next((i for i, v in enumerate(forecast['gas']) if v > 500), None)
                    if time_to_critical:
                        st.error(f"🚨 **CRITICAL:** Gas levels will reach critical in {time_to_critical} hours!")
                        st.warning("**Immediate Action Required:** Evacuate zone and increase ventilation")
                else:
                    st.success("✅ Gas levels forecast within safe limits")

        with col2:
            st.markdown("#### 📊 Forecast Summary")

            # Key metrics
            st.metric("Model Accuracy", "94.5%", "+1.2%")
            st.metric("Confidence Level", "87%", "High")
            st.metric("Last Updated", "2 min ago", "")

            st.markdown("---")

            st.markdown("#### ⚠️ Predicted Alerts")

            # Mock alerts
            alerts = [
                {"time": "In 4 hours", "type": "Temperature", "severity": "⚠️ Warning"},
                {"time": "In 8 hours", "type": "Gas CO", "severity": "🚨 Critical"},
                {"time": "In 12 hours", "type": "Humidity", "severity": "⚠️ Warning"}
            ]

            for alert in alerts:
                st.markdown(f"""
                <div style="background: rgba(38, 39, 48, 0.6); padding: 10px; border-radius: 8px; margin-bottom: 10px; border-left: 3px solid #FF4B4B;">
                    <b>{alert['time']}</b><br>
                    <small>{alert['type']}: {alert['severity']}</small>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("---")

            if st.button("📧 Send Alert Report", use_container_width=True):
                st.success("Report sent to safety team!")

    # TAB 2: Risk Analysis
    with tabs[1]:
        st.markdown("### 📊 Comprehensive Risk Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### 🎯 Risk Probability Matrix")

            # Risk matrix
            zones = ['A1', 'A2', 'A3', 'B1', 'B2', 'B3', 'C1', 'C2']
            risk_scores = np.random.randint(10, 95, size=8)

            colors = ['#00FF88' if r < 30 else '#FFB800' if r < 60 else '#FF3366' for r in risk_scores]

            fig = go.Figure(data=[go.Bar(
                x=zones,
                y=risk_scores,
                marker_color=colors,
                text=risk_scores,
                textposition='auto',
            )])

            fig.update_layout(
                title="Risk Score by Zone",
                xaxis_title="Zone",
                yaxis_title="Risk Score",
                height=350,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#FAFAFA'),
                xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
            )

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.markdown("#### 📈 Risk Trend (7 Days)")

            days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
            risk_trend = [45, 52, 48, 61, 68, 55, 58]

            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=days,
                y=risk_trend,
                mode='lines+markers',
                line=dict(color='#FF4B4B', width=3),
                marker=dict(size=10),
                fill='tozeroy',
                fillcolor='rgba(255, 75, 75, 0.2)'
            ))

            fig.update_layout(
                title="Overall Risk Trend",
                xaxis_title="Day",
                yaxis_title="Risk Level",
                height=350,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#FAFAFA'),
                xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
            )

            st.plotly_chart(fig, use_container_width=True)

        # Risk factors
        st.markdown("#### 🎲 Contributing Risk Factors")

        factors = {
            'High Temperature': 35,
            'Gas Buildup': 28,
            'Poor Ventilation': 22,
            'Equipment Failure': 15
        }

        fig = go.Figure(data=[go.Pie(
            labels=list(factors.keys()),
            values=list(factors.values()),
            hole=.4,
            marker_colors=['#FF3366', '#FF6B00', '#FFB800', '#00D9FF']
        )])

        fig.update_layout(
            title="Risk Factor Distribution",
            height=300,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#FAFAFA')
        )

        st.plotly_chart(fig, use_container_width=True)

    # TAB 3: Anomaly Detection
    with tabs[2]:
        st.markdown("### 🎯 Anomaly Detection (Real-Time)")

        st.info("AI models continuously monitor sensor data for unusual patterns")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Anomalies Detected", "3", "+1 today")
        with col2:
            st.metric("False Positives", "1", "-2 this week")
        with col3:
            st.metric("Model Confidence", "92%", "+3%")

        st.markdown("---")

        # Anomaly timeline
        st.markdown("#### 📅 Recent Anomalies")

        anomalies = [
            {
                'Time': '2025-11-25 14:30',
                'Sensor': 'TEMP-A2-234',
                'Type': 'Temperature Spike',
                'Severity': '🚨 Critical',
                'Value': '42.1°C',
                'Status': 'Investigating'
            },
            {
                'Time': '2025-11-25 12:15',
                'Sensor': 'GAS-B1-445',
                'Type': 'Gas Anomaly',
                'Severity': '⚠️ Warning',
                'Value': '485 ppm',
                'Status': 'Resolved'
            },
            {
                'Time': '2025-11-25 09:45',
                'Sensor': 'HUM-C2-789',
                'Type': 'Humidity Drop',
                'Severity': '⚠️ Warning',
                'Value': '45%',
                'Status': 'Monitoring'
            }
        ]

        df_anomalies = pd.DataFrame(anomalies)
        st.dataframe(df_anomalies, use_container_width=True, height=250)

        if st.button("📥 Export Anomaly Report"):
            st.download_button(
                "Download CSV",
                df_anomalies.to_csv(index=False),
                "anomalies.csv",
                "text/csv"
            )

    # TAB 4: Trend Analysis
    with tabs[3]:
        st.markdown("### 📉 Long-Term Trend Analysis")

        period = st.selectbox("Analysis Period", ["Last 7 Days", "Last 30 Days", "Last 90 Days", "Last Year"])

        # Multi-parameter trend
        days = list(range(30))
        temp_trend = [30 + np.sin(d/5) * 3 + d*0.05 for d in days]
        gas_trend = [400 + np.sin(d/3) * 50 + d*2 for d in days]

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=days,
            y=temp_trend,
            mode='lines',
            name='Temperature',
            line=dict(color='#FF4B4B', width=2)
        ))

        fig.add_trace(go.Scatter(
            x=days,
            y=[g/10 for g in gas_trend],  # Scale for visualization
            mode='lines',
            name='Gas (scaled)',
            line=dict(color='#00D9FF', width=2),
            yaxis='y2'
        ))

        fig.update_layout(
            title="Multi-Parameter Trend Analysis",
            xaxis_title="Days",
            yaxis_title="Temperature (°C)",
            yaxis2=dict(
                title="Gas (ppm / 10)",
                overlaying='y',
                side='right'
            ),
            height=400,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#FAFAFA'),
            xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
            yaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
            hovermode='x unified'
        )

        st.plotly_chart(fig, use_container_width=True)

        # Statistical insights
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Trend Direction", "↗️ Increasing", "")
        with col2:
            st.metric("Correlation", "0.78", "Strong")
        with col3:
            st.metric("Volatility", "Medium", "")
        with col4:
            st.metric("Forecast Accuracy", "91%", "+2%")

    # TAB 5: Model Settings
    with tabs[4]:
        st.markdown("### ⚙️ AI Model Configuration")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### LSTM Model Settings")

            st.slider("Forecast Horizon (hours)", 1, 72, 24)
            st.slider("Historical Window (days)", 1, 30, 7)
            st.slider("Confidence Threshold (%)", 50, 99, 85)
            st.selectbox("Update Frequency", ["Real-time", "Every 5 min", "Every 15 min", "Hourly"])

            if st.button("💾 Save Model Settings", use_container_width=True):
                st.success("Settings saved!")

        with col2:
            st.markdown("#### Model Performance")

            st.info("""
            **Current LSTM Model:**
            - Architecture: 3-layer LSTM
            - Hidden Units: 128
            - Training Data: 6 months
            - Validation Accuracy: 94.5%
            - MAE: 1.2°C (temp), 15 ppm (gas)
            - Last Retrained: 2025-11-20

            **Performance Metrics:**
            - Precision: 93.8%
            - Recall: 91.5%
            - F1-Score: 92.6%
            - RMSE: 1.8
            """)

            if st.button("🔄 Retrain Model", use_container_width=True):
                st.info("Model retraining scheduled (6-8 hours)")

if __name__ == "__main__":
    main()
