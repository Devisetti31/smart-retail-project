# Smart Retail Intelligence Platform

## 📌 Project Overview
A production-ready ML application combining traditional ML and classical NLP to provide real-time inferences on e-commerce data (Olist dataset). 

## 🏗️ Architecture
1. **Data Pipeline:** `src/data/` (Reproducible cleaning & feature engineering).
2. **Models:** Scikit-learn, XGBoost, LightGBM (Tracked with MLflow).
3. **Backend:** FastAPI (Serves models via REST).
4. **Frontend:** Streamlit (Interactive dashboard).
5. **Deployment:** Dockerized, deployed on Render (API) and Streamlit Cloud (UI).

## 🚀 Live Application
- **Streamlit UI:** [https://smart-retail-app.streamlit.app/]
- **FastAPI Docs:** [https://smart-retail-app-0wxq.onrender.com/docs]

## 📂 Repository Structure
- `notebooks/` : EDA and model experimentation.
- `app/` : FastAPI backend and Streamlit UI.
- `tests/` : Pytest suite for API validation.
- `docs/` : Detailed documentation (Data Dictionary, EDA, MLflow, Deployment).
- `artifacts/` : Serialized models (.joblib).

## 🛠️ Local Setup Instructions
1. Clone the repo: `git clone <repo_url>`
2. Install dependencies: `pip install -r requirements.txt`
3. Run FastAPI: `uvicorn app.api.main:app --port 3121`
4. Run Streamlit: `streamlit run app/ui/streamlit_app.py`

## 📊 Use Cases Implemented
- **Late Delivery Risk:** Binary Classification (LightGBM).
- **Delivery Duration:** Regression (LightGBM).
- **Review Intelligence:** Classical NLP (TF-IDF + Linear SVM).
- **Customer Segmentation:** Unsupervised (K-Means).
- **Sales Trend:** Time-based Regression.

## ⚠️ Disclaimer
The Olist dataset is historical (2016-2018). This application provides real-time inference on new inputs using models trained on historical data. It does not receive live Olist transactions.