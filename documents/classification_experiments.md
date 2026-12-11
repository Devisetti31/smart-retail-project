# Classification Experiments: Late Delivery Risk

## 1. Handling Class Imbalance
Olist has ~92.5% On-Time and ~7.5% Late orders. We applied `class_weight='balanced'` and optimized for ROC-AUC and Recall rather than Accuracy.

## 2. Model Comparison Table

| Algorithm | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **LightGBM** | ~0.81 | ~0.21 | ~0.65 | ~0.32 | **0.74** |
| **XGBoost** | ~0.80 | ~0.20 | ~0.66 | ~0.31 | **0.74** |
| Random Forest | ~0.82 | ~0.23 | ~0.61 | ~0.33 | 0.73 |
| Logistic Regression | ~0.76 | ~0.17 | ~0.70 | ~0.27 | 0.71 |

**Selected Model:** LightGBM (Highest ROC-AUC).

## 3. Threshold & Business Cost Analysis
- **Default Threshold (0.5):** Catches 65% of late deliveries, but misses 35%.
- **Recommended Threshold (0.3):** Lowers the bar to catch **80% of late deliveries**, increasing false alarms (precision drops to ~15%). 
- **Rationale:** False Negatives (missing a late delivery) cost the company far more in refunds and 1-star reviews than False Positives (giving an apology coupon to an on-time customer).