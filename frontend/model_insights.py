
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


def render_model_insights():

    st.title("Model Insights")
    st.write("Understand which features influence your trained ML model.")

    evaluation_data = st.session_state.get("modelflow_evaluation_data")

    if not evaluation_data:
        st.warning("Please train a model first in the Training Lab.")
        return

    feature_importance = evaluation_data.get("feature_importance")

    if not feature_importance:
        st.info(
            "Feature importance is not available yet. "
            "Update the training engine to calculate permutation importance."
        )
        return

    importance_df = pd.DataFrame(feature_importance)

    if not {"Feature", "Importance"}.issubset(importance_df.columns):
        st.error("Feature importance data has an unexpected format.")
        return

    importance_df = importance_df.sort_values(
        by="Importance", ascending=True
    )

    st.subheader("Feature Importance")

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.barh(
        importance_df["Feature"],
        importance_df["Importance"]
    )

    ax.set_xlabel("Importance score")
    ax.set_ylabel("Features")
    ax.set_title("Impact of Input Features")

    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

    st.subheader("Feature Importance Details")
    st.dataframe(
        importance_df.sort_values(
            by="Importance", ascending=False
        ),
        use_container_width=True
    )

    st.caption(
        "Higher scores indicate features that have a greater "
        "effect on model predictions. Negative scores can occur."
    )
