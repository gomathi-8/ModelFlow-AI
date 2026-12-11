
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def load_dataset(uploaded_file):
    """Load CSV or Excel datasets safely."""

    extension = uploaded_file.name.lower().split(".")[-1]

    uploaded_file.seek(0)

    if extension == "csv":
        errors = []

        for encoding in ["utf-8", "utf-8-sig", "latin-1"]:
            try:
                uploaded_file.seek(0)
                return pd.read_csv(uploaded_file, encoding=encoding)
            except UnicodeDecodeError as error:
                errors.append(str(error))

        raise ValueError("Unable to decode this CSV file.")

    elif extension in ["xlsx", "xls"]:
        uploaded_file.seek(0)
        return pd.read_excel(uploaded_file)

    else:
        raise ValueError("Please upload a CSV or Excel file.")


def render_dataset_studio():

    # ---------------- HEADER ----------------

    st.markdown(
        "<p style='color:#A78BFA;font-size:11px;"
        "font-weight:700;letter-spacing:2px'>"
        "DATA MANAGEMENT / EXPLORATION"
        "</p>",
        unsafe_allow_html=True
    )

    st.title("Dataset Studio")

    st.markdown(
        "Explore, inspect, clean and understand your datasets "
        "before machine learning."
    )

    st.divider()

    # ---------------- UPLOAD ----------------

    st.markdown("### Upload Dataset")

    uploaded_file = st.file_uploader(
        "Choose your CSV or Excel file",
        type=["csv", "xlsx", "xls"],
        help="Upload a dataset to begin data analysis."
    )

    if uploaded_file is None:

        st.markdown("""
        <div style="
            background:#121A2B;
            border:1px dashed #7954E8;
            border-radius:15px;
            padding:35px;
            text-align:center;
        ">
            <h2 style="color:#A78BFA">✦ Dataset Workspace</h2>
            <p style="color:#9BAAC1">
                Upload a CSV or Excel dataset to unlock
                data profiling, quality checks and visualizations.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.info(
            "Supported formats: CSV, XLSX and XLS"
        )

        return

    # ---------------- LOAD DATA ----------------

    try:
        df = load_dataset(uploaded_file)

        if df.empty:
            st.warning("Your uploaded dataset is empty.")
            return

        if len(df.columns) == 0:
            st.warning("No columns were found in this dataset.")
            return

        if len(df.columns) > 500:
            st.warning(
                "This dataset has more than 500 columns. "
                "Please reduce its size before analysis."
            )
            return

    except Exception as error:
        st.error(f"Unable to load dataset: {error}")
        return

    st.success(
        f"Successfully loaded: {uploaded_file.name}"
    )

    # ---------------- DATASET METRICS ----------------

    st.markdown("### Dataset Overview")

    rows, columns = df.shape

    missing_total = int(df.isna().sum().sum())

    duplicate_total = int(df.duplicated().sum())

    memory = df.memory_usage(deep=True).sum() / (1024 ** 2)

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Total Rows", f"{rows:,}")
    c2.metric("Total Columns", f"{columns:,}")
    c3.metric("Missing Values", f"{missing_total:,}")
    c4.metric("Duplicates", f"{duplicate_total:,}")
    c5.metric("Memory", f"{memory:.2f} MB")

    st.divider()

    # ---------------- TABS ----------------

    tabs = st.tabs([
        "Data Preview",
        "Data Quality",
        "Statistics",
        "Visualizations",
        "Data Cleaning"
    ])

    # ==================================================
    # TAB 1 - DATA PREVIEW
    # ==================================================

    with tabs[0]:

        st.markdown("### Dataset Preview")

        st.caption(
            f"Showing up to 100 rows from {rows:,} total records."
        )

        st.dataframe(
            df.head(100),
            use_container_width=True,
            height=400
        )

        st.markdown("### Column Information")

        column_info = pd.DataFrame({
            "Column Name": df.columns.astype(str),
            "Data Type": df.dtypes.astype(str).values,
            "Non-Null Count": df.notna().sum().values,
            "Missing Count": df.isna().sum().values,
            "Unique Values": df.nunique(dropna=True).values
        })

        st.dataframe(
            column_info,
            use_container_width=True,
            hide_index=True
        )

    # ==================================================
    # TAB 2 - DATA QUALITY
    # ==================================================

    with tabs[1]:

        st.markdown("### Data Quality Analysis")

        missing_df = pd.DataFrame({
            "Column": df.columns.astype(str),
            "Missing Values": df.isna().sum().values,
            "Missing Percentage": (
                df.isna().mean().values * 100
            ).round(2)
        })

        missing_df = missing_df.sort_values(
            "Missing Values",
            ascending=False
        )

        st.markdown("#### Missing Value Report")

        st.dataframe(
            missing_df,
            use_container_width=True,
            hide_index=True
        )

        columns_with_missing = missing_df[
            missing_df["Missing Values"] > 0
        ]

        if not columns_with_missing.empty:

            st.markdown("#### Missing Values Visualization")

            chart_data = columns_with_missing.set_index(
                "Column"
            )["Missing Values"]

            st.bar_chart(chart_data)

        else:
            st.success("No missing values detected!")

        st.divider()

        st.markdown("#### Duplicate Records")

        st.metric(
            "Duplicate Rows Found",
            duplicate_total
        )

        if duplicate_total > 0:
            st.warning(
                f"{duplicate_total} duplicate rows detected."
            )
        else:
            st.success("No duplicate rows found.")

        st.divider()

        st.markdown("#### Column Categories")

        numeric_count = len(
            df.select_dtypes(include=np.number).columns
        )

        categorical_count = len(
            df.select_dtypes(include=["object", "category"]).columns
        )

        datetime_count = len(
            df.select_dtypes(include=["datetime"]).columns
        )

        c1, c2, c3 = st.columns(3)

        c1.metric("Numerical Columns", numeric_count)
        c2.metric("Categorical Columns", categorical_count)
        c3.metric("DateTime Columns", datetime_count)

    # ==================================================
    # TAB 3 - STATISTICS
    # ==================================================

    with tabs[2]:

        st.markdown("### Statistical Summary")

        st.caption(
            "Numerical columns: mean, standard deviation, "
            "minimum, maximum and quartiles."
        )

        numeric_df = df.select_dtypes(include=np.number)

        if not numeric_df.empty:

            st.dataframe(
                numeric_df.describe().T,
                use_container_width=True
            )

        else:
            st.info(
                "No numerical columns are available "
                "for statistical analysis."
            )

        st.divider()

        st.markdown("### Categorical Summary")

        categorical_df = df.select_dtypes(
            include=["object", "category", "bool"]
        )

        if not categorical_df.empty:

            category_summary = pd.DataFrame({
                "Column": categorical_df.columns.astype(str),
                "Unique Values": [
                    categorical_df[col].nunique()
                    for col in categorical_df.columns
                ],
                "Most Frequent Value": [
                    categorical_df[col].mode().iloc[0]
                    if not categorical_df[col].mode().empty
                    else "N/A"
                    for col in categorical_df.columns
                ]
            })

            st.dataframe(
                category_summary,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No categorical columns found.")

    # ==================================================
    # TAB 4 - VISUALIZATIONS
    # ==================================================

    with tabs[3]:

        st.markdown("### Data Visualization Studio")

        numeric_columns = df.select_dtypes(
            include=np.number
        ).columns.tolist()

        categorical_columns = df.select_dtypes(
            include=["object", "category", "bool"]
        ).columns.tolist()

        if numeric_columns:

            st.markdown("#### Numerical Distribution")

            selected_numeric = st.selectbox(
                "Choose a numerical column",
                numeric_columns,
                key="numeric_visual"
            )

            fig, ax = plt.subplots(figsize=(9, 4))

            values = df[selected_numeric].dropna()

            if len(values) > 0:

                ax.hist(
                    values,
                    bins=25,
                    edgecolor="black",
                    alpha=0.8
                )

                ax.set_title(
                    f"Distribution of {selected_numeric}"
                )

                ax.set_xlabel(selected_numeric)
                ax.set_ylabel("Frequency")

                st.pyplot(fig)
                plt.close(fig)

            else:
                st.info("This column contains no valid values.")

        else:
            st.info("No numerical columns available for charts.")

        st.divider()

        if categorical_columns:

            st.markdown("#### Category Distribution")

            selected_category = st.selectbox(
                "Choose a categorical column",
                categorical_columns,
                key="category_visual"
            )

            category_counts = (
                df[selected_category]
                .astype("string")
                .fillna("Missing")
                .value_counts()
                .head(15)
            )

            st.bar_chart(category_counts)

            st.caption(
                "Showing the 15 most frequent categories."
            )

        else:
            st.info("No categorical columns available for charts.")

        st.divider()

        if len(numeric_columns) >= 2:

            st.markdown("#### Correlation Analysis")

            correlation = df[numeric_columns].corr()

            fig, ax = plt.subplots(figsize=(9, 5))

            image = ax.imshow(
                correlation,
                cmap="coolwarm",
                vmin=-1,
                vmax=1,
                aspect="auto"
            )

            ax.set_xticks(range(len(numeric_columns)))
            ax.set_yticks(range(len(numeric_columns)))

            ax.set_xticklabels(
                numeric_columns,
                rotation=45,
                ha="right"
            )

            ax.set_yticklabels(numeric_columns)

            ax.set_title("Feature Correlation Matrix")

            fig.colorbar(image, ax=ax)

            fig.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        else:
            st.info(
                "At least two numerical columns are needed "
                "for correlation analysis."
            )

    # ==================================================
    # TAB 5 - DATA CLEANING
    # ==================================================

    with tabs[4]:

        st.markdown("### Data Cleaning Workspace")

        st.warning(
            "Cleaning operations are applied to a working copy. "
            "Your original uploaded file remains unchanged."
        )

        st.markdown("#### Handle Missing Values")

        missing_method = st.selectbox(
            "Choose a missing value strategy",
            [
                "Keep Missing Values",
                "Remove Rows with Missing Values",
                "Fill Numerical with Median",
                "Fill Numerical with Mean",
                "Fill Missing Values with Mode"
            ]
        )

        st.markdown("#### Remove Duplicates")

        remove_duplicates = st.checkbox(
            "Remove duplicate rows",
            value=False
        )

        if st.button(
            "Apply Cleaning",
            type="primary",
            use_container_width=True
        ):

            cleaned_df = df.copy()

            if missing_method == "Remove Rows with Missing Values":

                cleaned_df = cleaned_df.dropna()

            elif missing_method == "Fill Numerical with Median":

                for col in cleaned_df.select_dtypes(
                    include=np.number
                ).columns:

                    median = cleaned_df[col].median()

                    if pd.notna(median):
                        cleaned_df[col] = (
                            cleaned_df[col].fillna(median)
                        )

            elif missing_method == "Fill Numerical with Mean":

                for col in cleaned_df.select_dtypes(
                    include=np.number
                ).columns:

                    mean = cleaned_df[col].mean()

                    if pd.notna(mean):
                        cleaned_df[col] = (
                            cleaned_df[col].fillna(mean)
                        )

            elif missing_method == "Fill Missing Values with Mode":

                for col in cleaned_df.columns:

                    modes = cleaned_df[col].mode(
                        dropna=True
                    )

                    if not modes.empty:
                        cleaned_df[col] = (
                            cleaned_df[col].fillna(modes.iloc[0])
                        )

            if remove_duplicates:

                cleaned_df = cleaned_df.drop_duplicates()

            st.session_state["modelflow_cleaned_dataset"] = (
                cleaned_df
            )

            st.success("Dataset cleaning completed!")

        # DISPLAY CLEANED DATA

        if "modelflow_cleaned_dataset" in st.session_state:

            cleaned_df = st.session_state[
                "modelflow_cleaned_dataset"
            ]

            st.divider()

            st.markdown("### Cleaned Dataset Results")

            c1, c2, c3 = st.columns(3)

            c1.metric("Original Rows", f"{len(df):,}")

            c2.metric(
                "Cleaned Rows",
                f"{len(cleaned_df):,}"
            )

            c3.metric(
                "Remaining Missing Values",
                f"{int(cleaned_df.isna().sum().sum()):,}"
            )

            st.dataframe(
                cleaned_df.head(100),
                use_container_width=True
            )

            csv_data = cleaned_df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="Download Cleaned Dataset (CSV)",
                data=csv_data,
                file_name="modelflow_cleaned_dataset.csv",
                mime="text/csv",
                use_container_width=True
            )

            st.success(
                "Your cleaned dataset is ready to download."
            )
