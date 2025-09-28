# 🏠 California House Price Prediction

A machine learning project to predict house prices in California using a modular and reproducible pipeline.  
The project demonstrates **data ingestion, preprocessing, model training, evaluation**, and **experiment tracking** using **DVC**.

---

## 📌 What is this project?

This project aims to solve a **regression problem**: predicting house prices based on various features such as median income, number of rooms, location, etc., from the **California Housing dataset**.  

---

## 🤔 Why this project?

- The California Housing dataset is a **benchmark dataset** for regression tasks.  
- Illustrates a complete **ML workflow** with modular scripts and reproducibility.  
- Allows experimentation with **different models and hyperparameters**.  
- Demonstrates the use of **DVC** for pipeline orchestration and version control of data, models, and experiments.

---

## ⚙️ How was it built?

The project uses a **modular structure** in `src/` and `notebooks/`:

1. **Data Ingestion (`data_ingestion.py`)**
   - Loads raw California Housing data from CSV or external sources
   - Saves a copy of raw data for reproducibility

2. **Data Preprocessing (`data_preprocessing.py`)**
   - Cleans and transforms data
   - Handles missing values, feature scaling, encoding

3. **Model Training (`model_training.py`)**
   - Trains regression models (e.g., Linear Regression, Random Forest, XGBoost)
   - Supports hyperparameter tuning

4. **Model Evaluation (`model_evaluation.py`)**
   - Calculates metrics (RMSE, MAE, R²)
   - Generates evaluation plots

5. **Experiment Tracking (DVC)**
   - Pipeline stages defined in `dvc.yaml`
   - Track experiments, metrics, and model artifacts
   - `reports/` stores visualizations and evaluation results
   - `logs/` stores runtime logs

---

## 📂 Repository Structure

```
California-House-Price-Prediction/
│-- src/
│ ├── data_ingestion.py
│ ├── data_preprocessing.py
│ ├── model_training.py
│ └── model_evaluation.py
│
│-- notebooks/
│ └── house_price_experiments.ipynb # EDA + experiments
│
│-- data/ # (gitignored) raw & processed datasets
│-- models/ # (gitignored) trained models / artifacts
│-- reports/ # Generated plots, evaluation metrics
│-- logs/ # Runtime logs
│-- artifacts/ # DVC or model artifacts
│-- dvc.yaml # DVC pipeline stages
│-- params.yaml # Pipeline hyperparameters
│-- requirements.txt
│-- README.md
│-- .gitignore
```

## 📊Logging & Reports

- Runtime logs saved in logs/
- Evaluation metrics, plots, and reports saved in reports/
- Model artifacts saved in artifacts/

## 💻Tech Stack

- Python 3.8+
- pandas, numpy, scikit-learn
- matplotlib, seaborn for visualization
- DVC for pipeline orchestration and experiment tracking
- Joblib / cloud storage for saving model artifacts

## 👨‍💻Author

Shayan Ali
GitHub: @Shayan03447