# MLflow Experiment Tracking & Model Registry

## 1. Experiment Setup
Configured MLflow with a local SQLite tracking server. Created 5 separate experiments:
1. `Delivery_Duration_Regression`
2. `Late_Delivery_Classification`
3. `Sales_Forecasting`
4. `Customer_Segmentation`
5. `Review_Sentiment`

## 2. What is Logged?
- **Tags:** `dataset_version`, `feature_set_version`.
- **Parameters:** Hyperparameters (`learning_rate`, `max_depth`).
- **Metrics:** MAE, RMSE, R², ROC-AUC, F1-Score.
- **Artifacts:** Confusion matrices, ROC curves, and the actual model files.

## 3. Model Registry & Selection Rationale
- **`DeliveryDurationRegressor`**: Registered **LightGBM**. *Rationale:* Lowest MAE (4.9 days) compared to 8 other algorithms.
- **`LateDeliveryClassifier`**: Registered **LightGBM**. *Rationale:* Highest ROC-AUC (0.74). Applied a custom threshold of 0.3 to prioritize Recall.
- **`ReviewSentimentAnalyzer`**: Registered **Linear SVM**. *Rationale:* Highest Macro F1-Score (0.65) on the imbalanced dataset.