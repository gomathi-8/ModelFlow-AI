# ModelFlow AI

End-to-end machine learning engineering platform built with Streamlit.
Build, train, evaluate, deploy and monitor models from one workspace.

## Modules

| Module | Purpose |
|---|---|
| Overview | Workspace status and quick access to every module |
| Dataset Studio | Upload, inspect, clean and prepare datasets |
| Training Lab | Train and compare machine learning algorithms |
| Model Evaluation | Evaluate model performance using ML metrics |
| Model Registry | Manage and access trained models |
| Deployment Hub | Deploy a trained model through an API |
| Model Insights | Understand predictions and explainability |
| Live Monitoring | Monitor model behaviour and performance |

## Interface

- Obsidian `#0A0A0A`, cerulean `#007BA7` and neon pink `#FF2D95` theme
- Animated neural network background and ML pipeline artwork
- Tab navigation, popup dialogs and button hover effects

## Tech stack

Python, Streamlit, pandas, scikit-learn, joblib, SQLite

## Project structure

```
ModelFlow_AI/
├── .streamlit/config.toml    # theme colors
├── database/                 # model registry and prediction log databases
├── frontend/
│   ├── dashboard.py          # main entry point
│   ├── style_v2.py           # background and button styles
│   ├── dataset_studio.py
│   ├── training_lab.py
│   ├── model_evaluation.py
│   ├── model_registry_page.py
│   ├── deployment_hub.py
│   ├── model_insights.py
│   ├── live_monitoring.py
│   └── theme.py
├── ml_engine/trainer.py      # model training
├── models/                   # saved models
├── monitoring/               # prediction logging
├── registry/                 # model registry logic
├── requirements.txt
└── README.md
```

## Getting started

Run these from the `ModelFlow_AI` folder.

```bash
python -m venv venv
venv\Scripts\activate            # Windows
# source venv/bin/activate       # macOS / Linux
pip install -r requirements.txt
streamlit run frontend/dashboard.py
```

The app opens at http://localhost:8501

## Usage

1. Upload a CSV in **Dataset Studio**
2. Train models in **Training Lab**
3. Check results in **Model Evaluation**
4. Manage the model in **Model Registry**
5. Deploy it from **Deployment Hub**
6. Review **Model Insights** and **Live Monitoring**

## Author

GOMATHI S
