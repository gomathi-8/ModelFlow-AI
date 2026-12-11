import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


def render_model_evaluation():

    st.title("Model Evaluation")
    st.write("Understand and evaluate your trained machine learning model.")

    evaluation = st.session_state.get("modelflow_evaluation_data")
    best_model = st.session_state.get("modelflow_best_model")

    if evaluation is None or best_model is None:
        st.warning("Please train a model in Training Lab first.")
        return

    task = evaluation["task"]
    actual = evaluation["actual"]
    predicted = evaluation["predicted"]

    st.subheader("Best Model Overview")

    st.success(f"Selected Model: {best_model['Model']}")

    metrics = {
        key: value
        for key, value in best_model.items()
        if key != "Model"
    }

    columns = st.columns(len(metrics))

    for column, (name, value) in zip(columns, metrics.items()):
        column.metric(name, value)

    st.divider()

    if task == "Classification":

        st.subheader("Confusion Matrix")

        matrix = np.array(evaluation["confusion_matrix"])
        labels = evaluation["labels"]

        fig, ax = plt.subplots(figsize=(7, 5))

        image = ax.imshow(matrix, cmap="Purples")

        ax.set_xticks(range(len(labels)))
        ax.set_yticks(range(len(labels)))

        ax.set_xticklabels(labels, rotation=30, ha="right")
        ax.set_yticklabels(labels)

        ax.set_xlabel("Predicted Label")
        ax.set_ylabel("Actual Label")
        ax.set_title("Confusion Matrix")

        for i in range(len(labels)):
            for j in range(len(labels)):
                ax.text(
                    j, i, matrix[i, j],
                    ha="center",
                    va="center",
                    color="black"
                )

        fig.colorbar(image, ax=ax)
        fig.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

        st.divider()

        st.subheader("Classification Report")

        report = evaluation["classification_report"]

        report_df = pd.DataFrame(report).transpose()

        st.dataframe(
            report_df.round(3),
            use_container_width=True
        )

        st.caption(
            "Precision measures prediction correctness. "
            "Recall measures how many actual class examples were found. "
            "F1-score balances precision and recall."
        )

    else:

        actual = np.array(actual, dtype=float)
        predicted = np.array(predicted, dtype=float)

        st.subheader("Actual vs Predicted Values")

        fig, ax = plt.subplots(figsize=(7, 5))

        ax.scatter(actual, predicted)

        minimum = min(actual.min(), predicted.min())
        maximum = max(actual.max(), predicted.max())

        ax.plot(
            [minimum, maximum],
            [minimum, maximum],
            linestyle="--"
        )

        ax.set_xlabel("Actual Values")
        ax.set_ylabel("Predicted Values")
        ax.set_title("Actual vs Predicted")

        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

        st.divider()

        st.subheader("Residual Error Analysis")

        residuals = actual - predicted

        fig, ax = plt.subplots(figsize=(7, 5))

        ax.scatter(predicted, residuals)
        ax.axhline(y=0, linestyle="--")

        ax.set_xlabel("Predicted Values")
        ax.set_ylabel("Residual Error")
        ax.set_title("Residual Plot")

        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

        residual_df = pd.DataFrame({
            "Actual": actual,
            "Predicted": predicted,
            "Residual": residuals
        })

        st.subheader("Prediction Details")

        st.dataframe(
            residual_df.round(3),
            use_container_width=True
        )