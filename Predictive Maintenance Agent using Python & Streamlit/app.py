import streamlit as st
import pandas as pd
from maintenance_agent import get_maintenance_advice

st.title("🔧 Predictive Maintenance Agent")
st.caption("Analyze machine sensor data and predict maintenance needs")

file = st.file_uploader("Upload machine log CSV file", type=["csv"])

if file is not None:
    df = pd.read_csv(file)

    st.success("File uploaded successfully ✅")

    machines = df["MachineID"].unique()

    for m in machines:
        st.markdown("---")
        st.subheader(f"🛠 Machine ID: {m}")

        df_m = df[df["MachineID"] == m]

        # Detect anomalies
        anomalies = []
        if df_m["Temperature"].max() > 85:
            anomalies.append("High temperature detected")
        if df_m["Vibration"].mean() > 0.6:
            anomalies.append("High vibration detected")
        if df_m["Pressure"].max() > 140:
            anomalies.append("High pressure detected")

        anomaly_text = ", ".join(anomalies) if anomalies else "No significant issues."

        # Get maintenance advice
        advice = get_maintenance_advice(
            machine_id=m,
            avg_temp=df_m["Temperature"].mean(),
            avg_vib=df_m["Vibration"].mean(),
            avg_pres=df_m["Pressure"].mean(),
            anomalies=anomaly_text
        )

        st.text(advice)

