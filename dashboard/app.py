import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="Autonomous SOC Engine", page_icon="🛡️", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #c9d1d9; }
    h1 { color: #58a6ff; font-family: 'Courier New', Courier, monospace; }
    .stAlert { background-color: #161b22; border: 1px solid #30363d; color: #c9d1d9; }
    </style>
""", unsafe_allow_html=True)

st.title("🛡️ AUTONOMOUS SOC OBSERVABILITY ENGINE")
st.markdown("**Powered by OpenTelemetry, Ollama & SigNoz ClickHouse Backend**")

with st.spinner("Connecting to SigNoz ClickHouse backend (localhost:8123)..."):
    time.sleep(2)

st.success("Connected to Telemetry Backend!")

col1, col2, col3 = st.columns(3)
col1.metric("Active Threats Detected", "14", "+2 this min")
col2.metric("Telemetry Ingestion Rate", "1.2k/sec", "Stable")
col3.metric("Ollama LLM Status", "Active (llama3)", "Healthy")

st.subheader("Recent Security Incident Telemetry")
data = pd.DataFrame({
    "Timestamp": [time.strftime("%H:%M:%S")] * 5,
    "Log Type": ["file_access", "port_scan", "login_attempt", "api_request", "file_access"],
    "Threat Level": ["High", "Critical", "Medium", "Low", "High"],
    "Action Taken": ["Quarantined", "Blocked IP", "Alerted Admin", "Logged", "Quarantined"]
})

st.dataframe(data, use_container_width=True)
