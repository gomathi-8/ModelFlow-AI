import streamlit as st
import pandas as pd
import sys
from pathlib import Path

# Add the main project folder to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from ml_engine.trainer import train_models


def render_training_lab():

    st.title("Training Lab")
    st.write("Train, evaluate, and compare machine learning models.")

    df = st.session_state.get("modelflow_cleaned_dataset")

    if df is None:
        st.warning(
            "No dataset found. Please upload a dataset in Dataset Studio first."
        )
        return

    if not isinstance(df, pd.DataFrame) or df.empty:
        st.warning("Your dataset is empty. Please upload a valid dataset.")
        return

    st.subheader("Dataset Information")
    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Missing Values", int(df.isna().sum().sum()))

    st.divider()

    st.subheader("Configure Your Training")

    target_column = st.selectbox(
        "Select the target column",
        options=df.columns.tolist()
    )

    task = st.selectbox(
        "Select machine learning task",
        ["Classification", "Regression"]
    )

    st.info(
        "Classification predicts categories, such as Department. "
        "Regression predicts numerical values, such as Salary."
    )

    if st.button("Train Models", type="primary", use_container_width=True):

        with st.spinner("Training machine learning models..."):

            try:
                results, best_result, model_path, evaluation_data = train_models(
                 df,
                 target_column,
                  task
                )
               
                st.session_state["modelflow_evaluation_data"] = evaluation_data

                st.session_state["modelflow_training_results"] = results
                st.session_state["modelflow_best_model"] = best_result
                st.session_state["modelflow_model_path"] = model_path
                st.success("Model training completed successfully!")

            except Exception as error:
                st.error(f"Training failed: {error}")

    results = st.session_state.get("modelflow_training_results")

    if results:

        st.divider()
        st.subheader("Model Performance Comparison")

        results_df = pd.DataFrame(results)
        st.dataframe(results_df, use_container_width=True, hide_index=True)

        st.subheader("Best Performing Model")

        best = st.session_state["modelflow_best_model"]

        st.success(f"Best Model: {best['Model']}")

        metric_columns = st.columns(len(best) - 1)

        metric_names = [key for key in best if key != "Model"]

        for column, metric in zip(metric_columns, metric_names):
            column.metric(metric, best[metric])

        st.caption(
            f"Saved model location: {st.session_state['modelflow_model_path']}"
        )