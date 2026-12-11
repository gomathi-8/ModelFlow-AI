import streamlit as st
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from registry.model_registry import (
    register_model,
    get_registered_models
)


def render_model_registry():

    st.title("Model Registry")
    st.write("Register, track and manage your trained machine learning models.")

    st.divider()

    st.subheader("Register a Trained Model")

    model_path = st.session_state.get("modelflow_model_path")
    best_model = st.session_state.get("modelflow_best_model")
    evaluation = st.session_state.get("modelflow_evaluation_data")

    if model_path and best_model and evaluation:

        model_name = st.text_input(
            "Model Name",
            value="ModelFlow_Model"
        )

        algorithm = best_model["Model"]
        task = evaluation["task"]

        if task == "Classification":
            score = best_model["Accuracy"]
            score_label = "Accuracy"
        else:
            score = best_model["R²"]
            score_label = "R²"

        col1, col2, col3 = st.columns(3)

        col1.metric("Algorithm", algorithm)
        col2.metric("Task", task)
        col3.metric(score_label, score)

        if st.button(
            "Register Model",
            type="primary",
            use_container_width=True
        ):

            try:
                version = register_model(
                    model_name,
                    algorithm,
                    task,
                    score,
                    model_path
                )

                st.success(
                    f"Model registered successfully as version v{version}!"
                )

            except Exception as error:
                st.error(f"Registration failed: {error}")

    else:
        st.warning(
            "No trained model found. Go to Training Lab and train a model first."
        )

    st.divider()

    st.subheader("Registered Models")

    try:
        models_df = get_registered_models()

        if models_df.empty:
            st.info("No models have been registered yet.")

        else:
            st.metric("Total Registered Versions", len(models_df))

            display_df = models_df.drop(columns=["Model Path"])

            st.dataframe(
                display_df,
                use_container_width=True,
                hide_index=True
            )

            st.divider()
            st.subheader("Download a Model")

            selected_id = st.selectbox(
                "Select model version",
                options=models_df["ID"].tolist(),
                format_func=lambda model_id: (
                    f"{models_df.loc[models_df['ID'] == model_id, 'Model Name'].iloc[0]} "
                    f"- v{models_df.loc[models_df['ID'] == model_id, 'Version'].iloc[0]}"
                )
            )

            selected_model = models_df[
                models_df["ID"] == selected_id
            ].iloc[0]

            file_path = Path(selected_model["Model Path"])

            if file_path.exists():

                with open(file_path, "rb") as model_file:
                    model_bytes = model_file.read()

                st.download_button(
                    label="Download Selected Model",
                    data=model_bytes,
                    file_name=file_path.name,
                    mime="application/octet-stream",
                    use_container_width=True
                )

            else:
                st.error("The saved model file could not be found.")

    except Exception as error:
        st.error(f"Could not load model registry: {error}")