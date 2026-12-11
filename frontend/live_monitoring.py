import streamlit as st
import pandas as pd
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from monitoring.prediction_logger import (
    get_prediction_logs,
    get_monitoring_summary
)


def render_live_monitoring():

    st.title("Live Monitoring")
    st.write(
        "Monitor deployed model activity, prediction history "
        "and API request statistics."
    )

    st.divider()

    summary = get_monitoring_summary()
    logs = get_prediction_logs()

    # Summary metrics
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Requests",
        summary["total_requests"]
    )

    col2.metric(
        "Successful Predictions",
        summary["successful_requests"]
    )

    col3.metric(
        "Failed Requests",
        summary["failed_requests"]
    )

    st.divider()

    if not logs:
        st.info(
            "No prediction records found. Open Swagger UI and "
            "make some predictions using POST /predict."
        )
        return

    df = pd.DataFrame(logs)

    # Prediction distribution
    st.subheader("Prediction Distribution")

    prediction_counts = (
        df["prediction"]
        .value_counts()
        .rename_axis("Department")
        .reset_index(name="Predictions")
    )

    st.bar_chart(
        prediction_counts.set_index("Department")
    )

    st.divider()

    # Recent prediction history
    st.subheader("Recent Prediction History")

    display_df = df[
        ["id", "timestamp", "prediction", "model_name", "status"]
    ].copy()

    display_df.columns = [
        "ID",
        "Timestamp",
        "Prediction",
        "Model",
        "Status"
    ]

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Individual prediction details
    st.subheader("Prediction Details")

    selected_id = st.selectbox(
        "Select a prediction ID",
        options=df["id"].tolist()
    )

    selected = df[df["id"] == selected_id].iloc[0]

    st.write("**Input Data**")

    try:
        input_data = json.loads(selected["input_data"])
        st.json(input_data)
    except (TypeError, json.JSONDecodeError):
        st.write(selected["input_data"])

    st.write("**Predicted Result:**", selected["prediction"])
    st.write("**Model Used:**", selected["model_name"])

    # Download logs
    st.divider()

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Prediction Logs",
        data=csv_data,
        file_name="modelflow_prediction_logs.csv",
        mime="text/csv"
    )

    if st.button("Refresh Monitoring Data"):
        st.rerun()