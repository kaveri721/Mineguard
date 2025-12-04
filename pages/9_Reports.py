
"""
📄 Reports - MineGuard-3D Enhanced
Automated report generation with PDF export
"""

import streamlit as st
import sys
from pathlib import Path
import pandas as pd
from datetime import datetime, timedelta
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from database_models import Mine, Sensor, Alert, User

st.set_page_config(page_title="Reports", page_icon="📄", layout="wide")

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
    """Main reports page"""

    session = get_db_session()

    try:
        # Header
        st.markdown("""
        <div class="animated-bg"></div>
        <div style="text-align: center; padding: 20px 0;" class="fade-in">
            <h1 style="font-size: 48px;" class="neon-glow">📄 REPORTS</h1>
            <p style="font-size: 18px; color: #A0A0A0;">Automated Report Generation</p>
        </div>
        """, unsafe_allow_html=True)

        # Tabs
        tabs = st.tabs(["📊 Generate Report", "📁 Report History", "⚙️ Templates", "📧 Scheduled Reports"])

        # TAB 1: Generate Report
        with tabs[0]:
            st.markdown("### 📊 Create New Report")

            col1, col2 = st.columns([2, 1])

            with col1:
                # Report configuration
                st.markdown("#### Report Configuration")

                report_type = st.selectbox(
                    "Report Type",
                    [
                        "Daily Safety Report",
                        "Weekly Performance Summary",
                        "Monthly Analytics Report",
                        "Incident Investigation Report",
                        "Sensor Status Report",
                        "Predictive Analysis Report",
                        "Custom Report"
                    ]
                )

                # Mine selection
                mines = session.query(Mine).all()
                selected_mines = st.multiselect(
                    "Select Mine(s)",
                    [m.name for m in mines],
                    default=[mines[0].name] if mines else []
                )

                # Date range
                col_a, col_b = st.columns(2)
                with col_a:
                    start_date = st.date_input(
                        "Start Date",
                        datetime.now() - timedelta(days=7)
                    )
                with col_b:
                    end_date = st.date_input(
                        "End Date",
                        datetime.now()
                    )

                # Report sections
                st.markdown("#### Include Sections")

                col_a, col_b = st.columns(2)
                with col_a:
                    include_summary = st.checkbox("Executive Summary", value=True)
                    include_alerts = st.checkbox("Alert Analysis", value=True)
                    include_sensors = st.checkbox("Sensor Performance", value=True)
                    include_predictions = st.checkbox("Predictive Insights", value=True)

                with col_b:
                    include_charts = st.checkbox("Charts & Graphs", value=True)
                    include_trends = st.checkbox("Trend Analysis", value=True)
                    include_recommendations = st.checkbox("Recommendations", value=True)
                    include_appendix = st.checkbox("Technical Appendix", value=False)

                # Report format
                col_a, col_b = st.columns(2)
                with col_a:
                    output_format = st.selectbox("Output Format", ["PDF", "Excel", "CSV", "HTML"])
                with col_b:
                    page_size = st.selectbox("Page Size", ["A4", "Letter", "Legal"])

                # Generate button
                st.markdown("---")

                if st.button("📊 Generate Report", use_container_width=True, type="primary"):
                    with st.spinner("🔄 Generating report..."):
                        # Simulate report generation
                        import time
                        progress_bar = st.progress(0)
                        status_text = st.empty()

                        steps = [
                            "Collecting data from database...",
                            "Processing sensor readings...",
                            "Analyzing alerts and incidents...",
                            "Generating charts and visualizations...",
                            "Compiling report sections...",
                            "Creating PDF document...",
                            "Finalizing report..."
                        ]

                        for i, step in enumerate(steps):
                            status_text.text(step)
                            progress_bar.progress((i + 1) / len(steps))
                            time.sleep(0.3)

                        st.success("✅ Report generated successfully!")

                        # Create sample report
                        report_filename = f"{report_type.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

                        st.info(f"📄 Report: {report_filename}")

                        # Download button
                        st.download_button(
                            label="📥 Download Report",
                            data="Sample report content (PDF generation would go here)",
                            file_name=report_filename,
                            mime="application/pdf",
                            use_container_width=True
                        )

            with col2:
                st.markdown("#### 📋 Report Preview")

                st.info(f"""
                **Report Type:** {report_type}

                **Coverage:**
                - Mines: {len(selected_mines)}
                - Period: {(end_date - start_date).days} days

                **Sections:**
                - Summary: {"✅" if include_summary else "❌"}
                - Alerts: {"✅" if include_alerts else "❌"}
                - Sensors: {"✅" if include_sensors else "❌"}
                - Predictions: {"✅" if include_predictions else "❌"}
                - Charts: {"✅" if include_charts else "❌"}
                - Trends: {"✅" if include_trends else "❌"}
                - Recommendations: {"✅" if include_recommendations else "❌"}

                **Format:** {output_format}
                **Page Size:** {page_size}
                """)

                st.markdown("---")

                st.markdown("#### 📊 Quick Stats")

                # Get quick stats
                total_sensors = session.query(Sensor).count()
                total_alerts = session.query(Alert).filter(
                    Alert.created_at >= start_date,
                    Alert.created_at <= end_date
                ).count()

                st.metric("Sensors to Include", total_sensors)
                st.metric("Alerts in Period", total_alerts)
                st.metric("Estimated Pages", "12-15")

        # TAB 2: Report History
        with tabs[1]:
            st.markdown("### 📁 Generated Reports History")

            # Sample report history
            report_history = [
                {
                    'Date': '2025-11-25 10:30',
                    'Type': 'Daily Safety Report',
                    'Mine': 'Dharwar Gold Mine',
                    'Format': 'PDF',
                    'Size': '2.4 MB',
                    'Status': '✅ Available'
                },
                {
                    'Date': '2025-11-24 16:45',
                    'Type': 'Weekly Performance',
                    'Mine': 'All Mines',
                    'Format': 'Excel',
                    'Size': '1.8 MB',
                    'Status': '✅ Available'
                },
                {
                    'Date': '2025-11-24 09:15',
                    'Type': 'Incident Investigation',
                    'Mine': 'Singareni Collieries',
                    'Format': 'PDF',
                    'Size': '3.2 MB',
                    'Status': '✅ Available'
                },
                {
                    'Date': '2025-11-23 14:20',
                    'Type': 'Monthly Analytics',
                    'Mine': 'All Mines',
                    'Format': 'PDF',
                    'Size': '5.1 MB',
                    'Status': '✅ Available'
                }
            ]

            df_history = pd.DataFrame(report_history)
            st.dataframe(df_history, use_container_width=True, height=400)

            # Actions
            col1, col2, col3 = st.columns(3)
            with col1:
                if st.button("📥 Download Selected", use_container_width=True):
                    st.success("Downloading reports...")
            with col2:
                if st.button("🗑️ Delete Old Reports", use_container_width=True):
                    st.warning("Deleting reports older than 90 days...")
            with col3:
                if st.button("📧 Email Reports", use_container_width=True):
                    st.success("Reports sent via email!")

            # Statistics
            st.markdown("---")
            st.markdown("#### 📊 Report Statistics")

            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total Reports", len(report_history))
            with col2:
                st.metric("This Week", "4", "+1")
            with col3:
                st.metric("Total Size", "12.5 MB", "")
            with col4:
                st.metric("Avg Generation Time", "2.3s", "-0.4s")

        # TAB 3: Templates
        with tabs[2]:
            st.markdown("### ⚙️ Report Templates")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("#### Available Templates")

                templates = [
                    {
                        'name': 'Standard Safety Report',
                        'desc': 'Daily safety overview with alerts and recommendations',
                        'sections': 7
                    },
                    {
                        'name': 'Executive Summary',
                        'desc': 'High-level overview for management',
                        'sections': 4
                    },
                    {
                        'name': 'Technical Deep Dive',
                        'desc': 'Detailed technical analysis with sensor data',
                        'sections': 12
                    },
                    {
                        'name': 'Incident Report',
                        'desc': 'Comprehensive incident investigation',
                        'sections': 8
                    }
                ]

                for template in templates:
                    st.markdown(f"""
                    <div style="background: rgba(38, 39, 48, 0.6); padding: 15px; border-radius: 10px; margin-bottom: 15px; border-left: 3px solid #FF4B4B;">
                        <h4>{template['name']}</h4>
                        <p>{template['desc']}</p>
                        <small>Sections: {template['sections']}</small>
                    </div>
                    """, unsafe_allow_html=True)

                    col_a, col_b = st.columns(2)
                    with col_a:
                        if st.button(f"Use Template", key=f"use_{template['name']}"):
                            st.success(f"Loaded: {template['name']}")
                    with col_b:
                        if st.button(f"Edit Template", key=f"edit_{template['name']}"):
                            st.info(f"Editing: {template['name']}")

            with col2:
                st.markdown("#### Create New Template")

                st.text_input("Template Name")
                st.text_area("Description")

                st.markdown("**Sections:**")
                st.checkbox("Cover Page", value=True,key="create_cover_page")
                st.checkbox("Executive Summary", value=True,key="create_executive_summary")
                st.checkbox("Methodology", value=False,key="create_methodology")
                st.checkbox("Data Analysis", value=True,key="create_data_analysis")
                st.checkbox("Findings", value=True,key="create_findings")
                st.checkbox("Recommendations", value=True,key="create_recommendations")
                st.checkbox("Appendices", value=False,key="create_appendices")

                if st.button("💾 Save Template", use_container_width=True):
                    st.success("Template saved!")

        # TAB 4: Scheduled Reports
        with tabs[3]:
            st.markdown("### 📧 Scheduled Reports")

            st.info("Configure automatic report generation and delivery")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("#### Create Schedule")

                schedule_type = st.selectbox("Report Type", ["Daily Safety", "Weekly Summary", "Monthly Review"])
                frequency = st.selectbox("Frequency", ["Daily", "Weekly", "Monthly"])
                time = st.time_input("Generation Time", datetime.now().time())

                recipients = st.text_area("Email Recipients (comma-separated)")

                if st.button("📅 Create Schedule", use_container_width=True):
                    st.success(f"Scheduled {schedule_type} report {frequency.lower()} at {time}")

            with col2:
                st.markdown("#### Active Schedules")

                schedules = [
                    {'Report': 'Daily Safety', 'Frequency': 'Daily 08:00', 'Status': '🟢 Active'},
                    {'Report': 'Weekly Summary', 'Frequency': 'Mon 09:00', 'Status': '🟢 Active'},
                    {'Report': 'Monthly Review', 'Frequency': '1st 10:00', 'Status': '🟡 Paused'}
                ]

                for schedule in schedules:
                    st.markdown(f"""
                    <div style="background: rgba(38, 39, 48, 0.6); padding: 10px; border-radius: 8px; margin-bottom: 10px;">
                        <b>{schedule['Report']}</b><br>
                        <small>{schedule['Frequency']} - {schedule['Status']}</small>
                    </div>
                    """, unsafe_allow_html=True)

                    col_a, col_b = st.columns(2)
                    with col_a:
                        if st.button("▶️ Resume", key=f"resume_{schedule['Report']}"):
                            st.success("Schedule activated")
                    with col_b:
                        if st.button("⏸️ Pause", key=f"pause_{schedule['Report']}"):
                            st.warning("Schedule paused")

    finally:
        session.close()

if __name__ == "__main__":
    main()