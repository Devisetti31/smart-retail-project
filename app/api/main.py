from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
import joblib
import pandas as pd
import numpy as np
import os
from pathlib import Path
from deep_translator import GoogleTranslator

app = FastAPI(
    title="Smart Retail Intelligence API",
    description="Real-time inference API for Delivery, Late Risk, Segmentation, and NLP.",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parents[2]

models = {}

@app.on_event('startup')
def load_models():
    
    ARTIFACT_DIR = BASE_DIR / "artifacts"
    print("Loading Models....")
    # 1. Late Delivery Classification Pipeline
    try:
        models['late_delivery'] = joblib.load(ARTIFACT_DIR / "late_delivery_classifier.joblib")
        print("✅ Loaded Late Delivery Classifier")
    except Exception as e:
        print(f"❌ Failed to load Late Delivery model: {e}")
        
    # 2. Delivery Duration Regression Pipeline
    try:
        models['delivery_duration'] = joblib.load(ARTIFACT_DIR / "delivery_duration_regression_model.joblib")
        print("✅ Loaded Delivery Duration Regressor")
    except Exception as e:
        print(f"❌ Failed to load Delivery Duration model: {e}")
    # 3. Customer Segmentation Model & Scaler
    try:
        models['kmeans'] = joblib.load(ARTIFACT_DIR / "kmeans_customer_model.joblib")
        models['scaler'] = joblib.load(ARTIFACT_DIR / "customer_segmentation_scaler.joblib")
        print("✅ Loaded Segmentation Model")
    except Exception as e:
        print(f"❌ Failed to load Segmentation model: {e}")

    # 4. NLP Sentiment Pipeline
    try:
        models['sentiment'] = joblib.load(ARTIFACT_DIR / "sentiment_pipeline.joblib")
        print("✅ Loaded NLP Sentiment Model")
    except Exception as e:
        print(f"❌ Failed to load NLP model: {e}")
    
    # 5. Time forecasting
    try:
        # Adjust the path if your artifacts are stored elsewhere
        models['sales_forecast'] = joblib.load(ARTIFACT_DIR / "sales_forecast_model.joblib")
        models['sales_features'] = joblib.load(ARTIFACT_DIR / "last_known_sales_features.joblib")
        print("✅ Loaded Sales Forecast Model")
    except Exception as e:
        print(f"❌ Failed to load Sales Forecast model: {e}")

class LateDeliveryInput(BaseModel):
    estimated_lead_days: int = Field(..., ge=0, le=180)
    total_item_price: float = Field(..., ge=0)
    total_freight_value: float = Field(..., ge=0)
    total_items: int = Field(..., ge=1)
    total_payment_value: float = Field(..., ge=0)
    max_installments: int = Field(..., ge=1)
    purchase_month: int = Field(..., ge=1, le=12)
    purchase_day_of_week: int = Field(..., ge=0, le=6)
    purchase_hour: int = Field(..., ge=0, le=23)
    primary_product_category: str
    primary_seller_state: str
    customer_state: str
    primary_payment_type: str

class DeliveryDurationInput(BaseModel):
    total_item_price: float = Field(..., ge=0)
    total_freight_value: float = Field(..., ge=0)
    total_items: int = Field(..., ge=1)
    total_payment_value: float = Field(..., ge=0)
    primary_product_category: str
    primary_seller_state: str
    customer_state: str
    # ✅ ADD THESE THREE FIELDS:
    purchase_month: int = Field(..., ge=1, le=12)
    purchase_weekday: int = Field(..., ge=0, le=6)
    purchase_day: int = Field(..., ge=1, le=31)

class ReviewInput(BaseModel):
    text: str


class CustomerSegmentInput(BaseModel):
    recency_days: float = Field(..., ge=0)
    frequency: float = Field(..., ge=1)
    monetary_total: float = Field(..., ge=0)
    monetary_avg: float = Field(..., ge=0)
    avg_freight: float = Field(..., ge=0)
    avg_items_per_order: float = Field(..., ge=1)
    avg_review_score: float = Field(..., ge=1, le=5)
    category_diversity: float = Field(..., ge=1)

# 2. ADD THIS PYDANTIC MODEL
class ForecastInput(BaseModel):
    horizon_weeks: int = Field(..., ge=1, le=12, description="Number of weeks to forecast")


# --- Endpoints ---

@app.get('/health')
def health_check():
    print('Check if API is running and models are loaded')
    loaded_models = list(models.keys())
    return {"status": "ok", "models_loaded": loaded_models}

@app.post("/predict/late-delivery")
def predict_late_delivery(data: LateDeliveryInput):
    if 'late_delivery' not in models:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    # Convert input to DataFrame (matching training format)
    df = pd.DataFrame([data.model_dump()])
    
    # Predict probability
    proba = models['late_delivery'].predict_proba(df)[0][1]
    
    # Use custom threshold (0.3) based on business cost analysis
    threshold = 0.3
    risk_label = "HIGH RISK" if proba >= threshold else "LOW RISK"
    
    return {
        "late_delivery_probability": round(float(proba), 4),
        "risk_label": risk_label,
        "threshold_used": threshold
    }

@app.post("/predict/delivery-duration")
def predict_delivery_duration(data: DeliveryDurationInput):
    if 'delivery_duration' not in models:
        raise HTTPException(status_code=503, detail="Model not loaded")
        
    df = pd.DataFrame([data.model_dump()])
    
    # Predict days
    predicted_days = models['delivery_duration'].predict(df)[0]
    
    return {
        "estimated_delivery_days": int(np.floor((predicted_days)))
    }

@app.post("/analyze/review")
def analyze_review(data: ReviewInput):
    if 'sentiment' not in models:
        raise HTTPException(status_code=503, detail="Model not loaded")
        
    # Predict Sentiment directly on whatever text is sent
    sentiment = models['sentiment'].predict([data.text])[0]
    probabilities = models['sentiment'].predict_proba([data.text])[0]
    classes = models['sentiment'].classes_
    
    prob_dict = {cls: round(float(prob), 4) for cls, prob in zip(classes, probabilities)}
    
    return {
        "sentiment": sentiment,
        "confidence": max(prob_dict.values()),
        "class_probabilities": prob_dict
    }

@app.post("/segment/customer")
def segment_customer(data: CustomerSegmentInput):
    if 'kmeans' not in models or 'scaler' not in models:
        raise HTTPException(status_code=503, detail="Segmentation model or scaler not loaded")
    
    # 1. Create DataFrame
    df = pd.DataFrame([data.model_dump()])
    
    # 2. Apply Log Transformation (Exactly as done in Step 8)
    skewed_cols = ['recency_days', 'monetary_total', 'monetary_avg', 'avg_freight']
    for col in skewed_cols:
        df[col] = np.log1p(df[col])
        
    # 3. Dynamically get the exact feature names the scaler was trained on
    # Scikit-learn scalers save the feature names in `feature_names_in_`
    if hasattr(models['scaler'], 'feature_names_in_'):
        expected_features = list(models['scaler'].feature_names_in_)
    else:
        # Fallback just in case it was trained on numpy arrays
        expected_features = [
            'recency_days', 'frequency', 'monetary_total', 'monetary_avg', 
            'avg_freight', 'avg_items_per_order', 'avg_review_score', 'category_diversity'
        ]
        
    # 4. Reorder the DataFrame to EXACTLY match the scaler's expectation
    df = df[expected_features]
    
    # 5. Scale the data
    X_scaled = models['scaler'].transform(df)
    
    # 6. Predict Cluster
    cluster_id = int(models['kmeans'].predict(X_scaled)[0])
    
    # 7. Map Cluster ID to Business Profile
    profiles = {
        0: "One-Time Shopper (Low spend, high recency)",
        1: "Loyalist (Frequent buyer, recent purchase)",
        2: "High Roller (High monetary value)",
        3: "Unhappy Explorer (Low review score, high diversity)"
    }
    
    segment_name = profiles.get(cluster_id, f"Cluster {cluster_id}")
    
    return {
        "cluster_id": cluster_id,
        "segment_profile": segment_name
    }



@app.post("/forecast/sales")
def forecast_sales(data: ForecastInput):
    if 'sales_forecast' not in models or 'sales_features' not in models:
        raise HTTPException(status_code=503, detail="Sales forecasting model or features not loaded")
    
    model = models['sales_forecast']
    current_features = models['sales_features'].copy()
    
    predictions = []
    
    # Recursive Multi-Step Forecasting
    for i in range(data.horizon_weeks):
        # Create a DataFrame for the current step
        df_step = pd.DataFrame([current_features])
        
        # Predict the revenue for this week
        pred_revenue = float(model.predict(df_step)[0])
        pred_revenue = max(0, pred_revenue) # Revenue cannot be negative
        predictions.append(round(pred_revenue, 2))
        
        # Update features for the NEXT week (shift lags)
        current_features['lag_4_weeks'] = current_features['lag_2_weeks']
        current_features['lag_2_weeks'] = current_features['lag_1_week']
        current_features['lag_1_week'] = pred_revenue
        
        # Update rolling means
        current_features['rolling_mean_4w'] = (current_features['rolling_mean_4w'] * 3 + pred_revenue) / 4
        current_features['rolling_mean_8w'] = (current_features['rolling_mean_8w'] * 7 + pred_revenue) / 8
        
        # Update calendar features
        current_features['week_of_year'] = (current_features['week_of_year'] % 52) + 1
        current_features['is_black_friday'] = 0 # Reset flag

    return {
        "horizon_weeks": data.horizon_weeks,
        "forecast": predictions,
        "note": "Historical Olist data ends in 2018. This is a retrospective estimate based on the trained time-series model."
    }