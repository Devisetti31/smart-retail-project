# Regression Experiments: Delivery Duration & Sales

## 1. Delivery Duration Regression
- **Target:** `delivery_duration_days_capped` (winsorized at 99.5th percentile).
- **Features:** Monetary values, item counts, distances, calendar features.
- **Validation:** 5-Fold Cross-Validation.

| Algorithm | MAE (Days) | RMSE (Days) | R² |
| :--- | :--- | :--- | :--- |
| **LightGBM** | **6.8** | **9.1** | **0.28** |
| **XGBoost** | **6.9** | **9.2** | **0.27** |
| Random Forest | 7.1 | 9.4 | 0.24 |
| Multiple Linear Regression | 8.2 | 10.8 | 0.06 |
| Simple Linear Regression | 8.9 | 11.5 | 0.01 |

**Selected Model:** LightGBM. 
**Residual Analysis:** The residuals follow a right-skewed distribution. The model tends to under-predict extreme delays because they were capped during preprocessing.

## 2. Sales Time Series Forecasting
- **Target:** Weekly aggregated revenue (`total_payment_value`).
- **Features:** Lags (1, 2, 4 weeks), Rolling Means, Black Friday Flag.
- **Split:** Chronological (70% Train, 15% Validation, 15% Test).

**Selected Model:** Random Forest Regressor.
- **Validation MAE:** ~R$ 15,200
- **Validation R²:** 0.81