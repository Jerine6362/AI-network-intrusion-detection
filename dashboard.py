import streamlit as st
import pandas as pd
import time
import os

LOG_FILE = "reports/logs/live_alerts.csv"

st.set_page_config(page_title="AI Network IDS", layout="wide")

st.title("AI Real-Time Network Intrusion Dashboard")

placeholder = st.empty()

while True:

    if os.path.exists(LOG_FILE):
        df = pd.read_csv(LOG_FILE)

        with placeholder.container():

            st.metric("Total Packets", len(df))
            st.metric("Intrusions", len(df[df["prediction"] == "Intrusion"]))
            st.metric("Normal", len(df[df["prediction"] == "Normal"]))

            st.subheader("Recent Alerts")
            st.dataframe(df.tail(20))

            st.bar_chart(df["prediction"].value_counts())

    else:
        st.info("Waiting for packet data...")

    time.sleep(3)
