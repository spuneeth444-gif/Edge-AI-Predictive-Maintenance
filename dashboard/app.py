
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from pathlib import Path


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Edge AI Machine Monitoring",
    page_icon="⚙️",
    layout="wide"
)


# --------------------------------------------------
# INDUSTRIAL DASHBOARD THEME
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #101820;
    color: #E8F0F5;
}

h1 {
    color: #E8F0F5 !important;
    font-weight: 700 !important;
}

h2, h3 {
    color: #DCE8EF !important;
}

div[data-testid="stMetric"] {
    background-color: #1B2935;
    border: 1px solid #304453;
    padding: 18px;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #A9BBC8;
}

div[data-testid="stMetricValue"] {
    color: #35D0C3;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #304453;
    border-radius: 10px;
}

hr {
    border-color: #304453;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PROJECT FILE CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

SENSOR_FILE = (
    PROJECT_ROOT / "simulation" / "esp32_sensor_data.csv"
)

PREDICTION_FILE = (
    PROJECT_ROOT / "simulation" / "prediction_history.csv"
)


# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title("⚙️ EDGE AI | MACHINE MONITORING")

st.caption(
    "Live sensor monitoring and Random Forest machine "
    "condition classification"
)

st.divider()


# --------------------------------------------------
# LIVE DASHBOARD
# --------------------------------------------------

@st.fragment(run_every="2s")
def live_dashboard():

    # Check required files
    if not SENSOR_FILE.exists():
        st.warning("Waiting for ESP32 sensor data...")
        return

    if not PREDICTION_FILE.exists():
        st.warning("Waiting for Random Forest predictions...")
        return

    try:

        sensor_data = pd.read_csv(SENSOR_FILE)

        prediction_data = pd.read_csv(PREDICTION_FILE)

    except (
        pd.errors.EmptyDataError,
        pd.errors.ParserError,
        PermissionError
    ):

        st.warning("Data files are being updated. Retrying...")
        return

    if sensor_data.empty or prediction_data.empty:

        st.info("Waiting for live sensor readings and AI predictions...")
        return

    # Validate required prediction columns
    required_columns = [
        "Timestamp",
        "Temperature",
        "Vibration_RMS",
        "Vibration_Peak",
        "Predicted_Condition"
    ]

    if not all(
        column in prediction_data.columns
        for column in required_columns
    ):

        st.error("Prediction CSV format is incorrect.")
        return

    # Latest sensor and prediction
    latest_reading = sensor_data.iloc[-1]
    latest_prediction = prediction_data.iloc[-1]

    temperature = float(latest_prediction["Temperature"])
    vibration_rms = float(latest_prediction["Vibration_RMS"])
    vibration_peak = float(latest_prediction["Vibration_Peak"])

    humidity = float(latest_reading["Humidity"])

    machine_condition = str(
        latest_prediction["Predicted_Condition"]
    ).strip().upper()

    timestamp = latest_prediction["Timestamp"]

    # --------------------------------------------------
    # SYSTEM INFORMATION
    # --------------------------------------------------

    st.subheader("System Information")

    info_col1, info_col2 = st.columns(2)

    info_col1.metric(
        "Total Sensor Readings",
        len(sensor_data)
    )

    info_col2.metric(
        "Last Updated",
        str(timestamp)
    )

    st.divider()

    # --------------------------------------------------
    # MACHINE HEALTH STATUS
    # --------------------------------------------------

    st.subheader("Machine Health Status")

    status_config = {

        "NORMAL": {
            "color": "#16C784",
            "background": "#10352D",
            "message": "Machine operating within normal parameters.",
            "icon": "🟢"
        },

        "WARNING": {
            "color": "#F5B942",
            "background": "#403216",
            "message": "Abnormal sensor readings detected. Inspection recommended.",
            "icon": "🟠"
        },

        "FAULT": {
            "color": "#FF5C64",
            "background": "#421F25",
            "message": "Fault condition classified by the Random Forest model.",
            "icon": "🔴"
        }
    }

    status = status_config.get(
        machine_condition,
        {
            "color": "#A9BBC8",
            "background": "#263542",
            "message": "Unknown machine condition.",
            "icon": "⚪"
        }
    )

    st.markdown(
        f"""<div style="background-color:{status['background']}; border-left:6px solid {status['color']}; padding:22px; border-radius:12px; margin-bottom:20px;">
<div style="color:{status['color']}; font-size:24px; font-weight:bold;">
{status['icon']} MACHINE STATUS: {machine_condition}
</div>
<div style="color:#E8F0F5; font-size:15px; margin-top:10px;">
{status['message']}
</div>
<div style="color:#A9BBC8; font-size:13px; margin-top:12px;">
Latest AI prediction: {timestamp}
</div>
</div>""",
        unsafe_allow_html=True
    )

    # --------------------------------------------------
    # MACHINE HEALTH TREND
    # --------------------------------------------------

    st.subheader("Machine Health Trend")

    condition_scores = {
        "NORMAL": 0,
        "WARNING": 1,
        "FAULT": 2
    }

    if len(prediction_data) >= 10:

        recent_readings = prediction_data.tail(5)

        previous_readings = prediction_data.iloc[-10:-5]

        recent_score = (
            recent_readings["Predicted_Condition"]
            .str.upper()
            .map(condition_scores)
            .mean()
        )

        previous_score = (
            previous_readings["Predicted_Condition"]
            .str.upper()
            .map(condition_scores)
            .mean()
        )

        difference = recent_score - previous_score

        if difference > 0.2:

            st.error(
                "📉 DETERIORATING: Recent AI classifications "
                "indicate worsening machine conditions."
            )

        elif difference < -0.2:

            st.success(
                "📈 IMPROVING: Recent AI classifications "
                "indicate improving machine conditions."
            )

        else:

            st.info(
                "➡️ STABLE: Recent AI classifications "
                "are relatively consistent."
            )

    else:

        st.warning(
            "⏳ COLLECTING DATA: More predictions are needed "
            "to analyse the machine health trend."
        )

    # --------------------------------------------------
    # LIVE SENSOR READINGS
    # --------------------------------------------------

    st.subheader("Live Sensor Readings")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Temperature",
        f"{temperature:.2f} °C"
    )

    col2.metric(
        "Humidity",
        f"{humidity:.2f} %"
    )

    col3.metric(
        "Vibration RMS",
        f"{vibration_rms:.3f} g"
    )

    col4.metric(
        "Vibration Peak",
        f"{vibration_peak:.3f} g"
    )

    st.divider()

    # --------------------------------------------------
    # SENSOR MONITORING GRAPH
    # --------------------------------------------------

    st.subheader("Sensor Monitoring")

    graph_data = prediction_data.tail(30).copy()

    graph_data["Reading"] = range(1, len(graph_data) + 1)

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=graph_data["Reading"],
            y=graph_data["Temperature"],
            mode="lines+markers",
            name="Temperature (°C)"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=graph_data["Reading"],
            y=graph_data["Vibration_RMS"],
            mode="lines+markers",
            name="Vibration RMS (g)",
            yaxis="y2"
        )
    )

    fig.update_layout(
        title="Live Machine Sensor Trends",
        xaxis_title="Sensor Reading",
        yaxis=dict(
            title="Temperature (°C)"
        ),
        yaxis2=dict(
            title="Vibration RMS (g)",
            overlaying="y",
            side="right"
        ),
        height=450,
        hovermode="x unified",
        paper_bgcolor="#101820",
        plot_bgcolor="#1B2935",
        font=dict(color="#E8F0F5")
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # --------------------------------------------------
    # AI CLASSIFICATION
    # --------------------------------------------------

    st.subheader("AI Classification")

    st.info(
        "A Random Forest classifier implemented in C "
        "processes three sensor inputs: temperature, "
        "vibration RMS and vibration peak."
    )

    st.caption(
        "The model was trained and evaluated using synthetic "
        "sensor data. Live classifications are experimental."
    )

    # --------------------------------------------------
    # AI PREDICTION HISTORY
    # --------------------------------------------------

    st.subheader("🤖 AI Prediction History")

    prediction_display = (
        prediction_data.iloc[::-1]
        .head(50)
        .reset_index(drop=True)
    )

    st.dataframe(
        prediction_display,
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------------------
    # SENSOR EVENT LOG
    # --------------------------------------------------

    st.divider()

    st.subheader("📋 Machine Sensor Event Log")

    event_display = (
        sensor_data.iloc[::-1]
        .head(50)
        .reset_index(drop=True)
    )

    st.dataframe(
        event_display,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Edge AI Predictive Maintenance System | "
        "Live Wokwi MQTT sensor monitoring"
    )


# --------------------------------------------------
# START DASHBOARD
# --------------------------------------------------

live_dashboard()
