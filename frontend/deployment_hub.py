
import streamlit as st
import pandas as pd
import requests
import joblib
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "best_model.joblib"


def render_deployment_hub():

    st.title("Deployment Hub")
    st.write("Connect, test and make predictions using your trained ML model.")

    # API configuration
    api_url = st.text_input(
        "API Base URL",
        value="http://127.0.0.1:8000"
    ).rstrip("/")

    st.divider()

    # API status
    st.subheader("API Connection")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Check API Status"):
            try:
                response = requests.get(
                    f"{api_url}/health",
                    timeout=5
                )

                if response.status_code == 200:
                    st.success("API is running successfully!")
                    st.json(response.json())
                else:
                    st.error(f"API returned status {response.status_code}")

            except requests.RequestException:
                st.error("API is not running. Start FastAPI in another terminal.")

    with col2:
        st.markdown(
            f"[Open API Documentation]({api_url}/docs)"
        )

    st.divider()

    # Model information
    st.subheader("Deployed Model")

    if not MODEL_PATH.exists():
        st.warning("No trained model found. Train a model first.")
        return

    try:
        model = joblib.load(MODEL_PATH)

        st.success("Trained model found")

        feature_names = list(model.feature_names_in_)

        st.write("**Model file:** best_model.joblib")
        st.write(f"**Number of input features:** {len(feature_names)}")

    except Exception as error:
        st.error(f"Could not load model: {error}")
        return

    st.divider()

    # Reference dataset for dynamic inputs
    reference_df = st.session_state.get(
        "modelflow_reference_dataset"
    )

    if reference_df is None:
        reference_df = st.session_state.get(
            "modelflow_cleaned_dataset"
        )

    st.subheader("Make a Prediction")
    st.write("Enter the input values for your trained model.")

    features = {}

    with st.form("deployment_prediction_form"):

        for feature in feature_names:

            if reference_df is not None and feature in reference_df.columns:

                column = reference_df[feature]

                if pd.api.types.is_numeric_dtype(column):

                    default_value = float(
                        column.median()
                    )

                    features[feature] = st.number_input(
                        f"Enter {feature}",
                        value=default_value
                    )

                else:

                    options = (
                        column.dropna()
                        .astype(str)
                        .unique()
                        .tolist()
                    )

                    if options:
                        features[feature] = st.selectbox(
                            f"Select {feature}",
                            options
                        )
                    else:
                        features[feature] = st.text_input(
                            f"Enter {feature}"
                        )

            else:
                features[feature] = st.text_input(
                    f"Enter {feature}"
                )

        predict_button = st.form_submit_button(
            "Generate Prediction"
        )

    if predict_button:

        try:
            response = requests.post(
                f"{api_url}/predict",
                json={"features": features},
                timeout=15
            )

            if response.status_code == 200:

                result = response.json()

                st.success("Prediction generated successfully!")

                st.metric(
                    "Predicted Result",
                    str(result.get("prediction", "N/A"))
                )

                st.json(result)

            else:
                st.error(
                    f"Prediction failed: {response.text}"
                )

        except requests.RequestException as error:
            st.error(f"Could not connect to API: {error}")

    st.divider()

    st.caption(
        "ModelFlow AI | Machine Learning Deployment Platform"
    )
