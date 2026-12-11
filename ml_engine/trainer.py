
import os
import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from sklearn.model_selection import train_test_split
from sklearn.inspection import permutation_importance

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    r2_score,
    mean_absolute_error,
    confusion_matrix,
    classification_report
)

from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor


def train_models(df, target_column, task):

    if target_column not in df.columns:
        raise ValueError("Invalid target column.")

    data = df.dropna(subset=[target_column]).copy()

    if len(data) < 5:
        raise ValueError("At least 5 rows are required.")

    X = data.drop(columns=[target_column])
    y = data[target_column]

    if X.empty:
        raise ValueError("No feature columns found.")

    if task == "Classification":
        if y.nunique() < 2:
            raise ValueError("Classification requires at least 2 classes.")

        models = {
            "Logistic Regression": LogisticRegression(max_iter=1000),
            "Decision Tree": DecisionTreeClassifier(random_state=42),
            "Random Forest": RandomForestClassifier(
                n_estimators=100, random_state=42
            )
        }
        scoring_metric = "Accuracy"

    else:
        if not pd.api.types.is_numeric_dtype(y):
            raise ValueError("Regression requires a numeric target.")

        if y.nunique() < 2:
            raise ValueError("Regression requires at least 2 target values.")

        models = {
            "Linear Regression": LinearRegression(),
            "Decision Tree": DecisionTreeRegressor(random_state=42),
            "Random Forest": RandomForestRegressor(
                n_estimators=100, random_state=42
            )
        }
        scoring_metric = "R²"

    numeric_features = X.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_features = X.select_dtypes(
        exclude="number"
    ).columns.tolist()

    transformers = []

    if numeric_features:
        transformers.append((
            "numeric",
            Pipeline([
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler())
            ]),
            numeric_features
        ))

    if categorical_features:
        transformers.append((
            "categorical",
            Pipeline([
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("encoder", OneHotEncoder(handle_unknown="ignore"))
            ]),
            categorical_features
        ))

    stratify = None

    if task == "Classification":
        counts = y.value_counts()
        if counts.min() >= 2 and len(y) * 0.25 >= y.nunique():
            stratify = y

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=stratify
    )

    results = []
    trained_models = {}
    predictions_by_model = {}

    for model_name, model in models.items():

        # Create a fresh preprocessing pipeline for each model
        preprocessor = ColumnTransformer(
            transformers=transformers
        )

        pipeline = Pipeline([
            ("preprocessing", preprocessor),
            ("model", model)
        ])

        pipeline.fit(X_train, y_train)
        predictions = pipeline.predict(X_test)

        if task == "Classification":

            metrics = {
                "Accuracy": round(
                    accuracy_score(y_test, predictions), 4
                ),
                "Precision": round(
                    precision_score(
                        y_test,
                        predictions,
                        average="weighted",
                        zero_division=0
                    ), 4
                ),
                "Recall": round(
                    recall_score(
                        y_test,
                        predictions,
                        average="weighted",
                        zero_division=0
                    ), 4
                ),
                "F1 Score": round(
                    f1_score(
                        y_test,
                        predictions,
                        average="weighted",
                        zero_division=0
                    ), 4
                )
            }

            score = metrics["Accuracy"]

        else:

            score = r2_score(y_test, predictions)

            if pd.isna(score):
                score = 0.0

            metrics = {
                "R²": round(float(score), 4),
                "MAE": round(
                    mean_absolute_error(y_test, predictions), 4
                )
            }

        results.append({
            "Model": model_name,
            **metrics
        })

        trained_models[model_name] = pipeline
        predictions_by_model[model_name] = predictions

    # Select the best-performing model
    best_result = max(
        results,
        key=lambda result: result[scoring_metric]
    )

    best_name = best_result["Model"]
    best_model = trained_models[best_name]
    best_predictions = predictions_by_model[best_name]

    # Calculate permutation feature importance
    importance_result = permutation_importance(
        best_model,
        X_test,
        y_test,
        n_repeats=5,
        random_state=42
    )

    feature_importance = pd.DataFrame({
        "Feature": X_test.columns,
        "Importance": importance_result.importances_mean
    }).sort_values(
        by="Importance",
        ascending=False
    )

    # Save the best model
    os.makedirs("models", exist_ok=True)

    model_path = os.path.join(
        "models",
        "best_model.joblib"
    )

    joblib.dump(best_model, model_path)

    # Store evaluation information
    evaluation_data = {
        "task": task,
        "actual": y_test.tolist(),
        "predicted": best_predictions.tolist(),

        # New feature importance information
        "feature_importance": feature_importance.to_dict(
            orient="records"
        )
    }

    if task == "Classification":

        labels = sorted(
            set(y_test.tolist()) | set(best_predictions.tolist()),
            key=str
        )

        evaluation_data["labels"] = labels

        evaluation_data["confusion_matrix"] = confusion_matrix(
            y_test,
            best_predictions,
            labels=labels
        ).tolist()

        evaluation_data["classification_report"] = classification_report(
            y_test,
            best_predictions,
            labels=labels,
            output_dict=True,
            zero_division=0
        )

    return results, best_result, model_path, evaluation_data
