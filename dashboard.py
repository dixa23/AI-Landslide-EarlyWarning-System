# dashboard.py

"""
AI-Based Landslide Early Warning System
--------------------------------------

Streamlit dashboard for monitoring slope stability
in open-pit coal mines.

Purpose:
--------
To provide real-time monitoring and early warning
alerts for mine workers and operators.

Features:
---------
- Real-time sensor simulation
- Time-series monitoring
- Risk classification
- Worker safety alerts
- Industrial safety themed UI
- Auto-refresh system
"""

import streamlit as st
import pandas as pd
import time

from data_simulator import generate_mine_data
from preprocessing import preprocess_data
from risk_engine import generate_risk_report


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="Coal Mine Landslide Warning System",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# INDUSTRIAL SAFETY THEME
# ---------------------------------------------------------

st.markdown("""
<style>

body {
    background-color: #0E1117;
    color: white;
}

.main {
    background-color: #0E1117;
}

h1, h2, h3 {
    color: #F8F9FA;
}

div[data-testid="metric-container"] {
    background-color: #1C1F26;
    border: 2px solid #444;
    padding: 15px;
    border-radius: 12px;
}

.stAlert {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

st.title("⛏ AI-Based Landslide Early Warning System")

st.subheader(
    "Open-Pit Coal Mine Safety Monitoring Dashboard"
)

st.markdown("---")

# ---------------------------------------------------------
# AUTO REFRESH
# ---------------------------------------------------------
# Dashboard refreshes automatically every 5 seconds
# to simulate real-time mine monitoring.
# ---------------------------------------------------------

refresh_interval = 5

placeholder = st.empty()

with placeholder.container():

    # ---------------------------------------------------------
    # GENERATE RAW SENSOR DATA
    # ---------------------------------------------------------

    raw_df = generate_mine_data(samples=100)

    # ---------------------------------------------------------
    # PREPROCESS DATA
    # ---------------------------------------------------------

    processed_df = preprocess_data(raw_df)

    # ---------------------------------------------------------
    # GENERATE RISK REPORT
    # ---------------------------------------------------------

    report = generate_risk_report(raw_df)

    # ---------------------------------------------------------
    # CURRENT STATUS
    # ---------------------------------------------------------

    latest = report.iloc[-1]

    current_risk = latest["risk_level"]

    # ---------------------------------------------------------
    # RISK COLOR CODING
    # ---------------------------------------------------------

    risk_colors = {
        "Safe": "green",
        "Watch": "yellow",
        "Warning": "orange",
        "Evacuate": "red"
    }

    risk_color = risk_colors[current_risk]

    # ---------------------------------------------------------
    # CURRENT RISK DISPLAY
    # ---------------------------------------------------------

    st.markdown("## Current Mine Safety Status")

    st.markdown(
        f"""
        <div style="
            background-color:{risk_color};
            padding:20px;
            border-radius:15px;
            text-align:center;
            color:black;
            font-size:35px;
            font-weight:bold;
        ">
            CURRENT RISK LEVEL: {current_risk}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    # ---------------------------------------------------------
    # LIVE SENSOR METRICS
    # ---------------------------------------------------------

    st.write("## Real-Time Sensor Readings")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Rainfall",
            f"{latest['rainfall_mm']:.2f} mm"
        )

    with col2:
        st.metric(
            "Soil Moisture",
            f"{latest['soil_moisture_percent']:.2f}%"
        )

    with col3:
        st.metric(
            "Slope Tilt",
            f"{latest['slope_tilt_degree']:.2f}°"
        )

    with col4:
        st.metric(
            "Ground Vibration",
            f"{latest['ground_vibration']:.2f}"
        )

    st.markdown("---")

    # ---------------------------------------------------------
    # WORKER SAFETY ALERTS
    # ---------------------------------------------------------

    st.write("## Worker Safety Alerts")

    if current_risk == "Safe":

        st.success(
            "✅ Mine slope conditions are stable."
        )

    elif current_risk == "Watch":

        st.warning(
            "⚠ Monitoring required. "
            "Slight instability detected."
        )

    elif current_risk == "Warning":

        st.warning(
            "🚧 WARNING: Dangerous slope conditions detected. "
            "Prepare workers for possible evacuation."
        )

    elif current_risk == "Evacuate":

        st.error(
            "🚨 EMERGENCY EVACUATION REQUIRED! "
            "High probability of landslide detected."
        )

    st.markdown("---")

    # ---------------------------------------------------------
    # TIME-SERIES GRAPHS
    # ---------------------------------------------------------

    st.write("## Sensor Trend Analysis")

    st.write("### Rainfall Trend")
    st.line_chart(
        report.set_index("timestamp")["rainfall_mm"]
    )

    st.write("### Soil Moisture Trend")
    st.line_chart(
        report.set_index("timestamp")[
            "soil_moisture_percent"
        ]
    )

    st.write("### Slope Tilt Trend")
    st.line_chart(
        report.set_index("timestamp")[
            "slope_tilt_degree"
        ]
    )

    st.write("### Ground Vibration Trend")
    st.line_chart(
        report.set_index("timestamp")[
            "ground_vibration"
        ]
    )

    st.markdown("---")

    # ---------------------------------------------------------
    # RISK DISTRIBUTION
    # ---------------------------------------------------------

    st.write("## Risk Level Distribution")

    risk_counts = report["risk_level"].value_counts()

    st.bar_chart(risk_counts)

    st.markdown("---")

    # ---------------------------------------------------------
    # SENSOR DATA TABLE
    # ---------------------------------------------------------

    st.write("## Mine Monitoring Data")

    st.dataframe(
        report,
        use_container_width=True
    )

    st.markdown("---")

    # ---------------------------------------------------------
    # PREPROCESSED DATA
    # ---------------------------------------------------------

    st.write("## Preprocessed AI-Ready Data")

    st.dataframe(
        processed_df,
        use_container_width=True
    )

    st.markdown("---")

    # ---------------------------------------------------------
    # CSV DOWNLOAD
    # ---------------------------------------------------------

    csv = report.to_csv(index=False)

    st.download_button(
        label="⬇ Download Monitoring Report",
        data=csv,
        file_name="mine_monitoring_report.csv",
        mime="text/csv"
    )

    st.markdown("---")

    # ---------------------------------------------------------
    # FOOTER
    # ---------------------------------------------------------

    st.caption(
        "AI-Based Landslide Early Warning System "
        "for Coal Mine Worker Safety"
    )

# ---------------------------------------------------------
# REAL-TIME AUTO REFRESH
# ---------------------------------------------------------

time.sleep(refresh_interval)

st.rerun()