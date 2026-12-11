# Model Optimization & Final Selection

## 1. Hyperparameter Tuning
We used `RandomizedSearchCV` (or `GridSearchCV`) to tune the top models:
- **LightGBM (Regression & Classification):** Tuned `n_estimators`, `learning_rate`, `max_depth`, `num_leaves`, and `min_child_samples`.
- **Linear SVM (NLP):** Tuned the `C` regularization parameter.

## 2. Bias-Variance Trade-off
- We restricted `max_depth` in tree-based models to prevent overfitting (memorizing noise).
- We used `Ridge` and `Lasso` for linear models to penalize large coefficients and reduce variance.
- We used Stratified K-Fold Cross-Validation to ensure stable performance metrics across folds.

## 3. Model Selection Rationale
- **Regression:** LightGBM was selected because it significantly outperformed linear models (lower MAE and RMSE), capturing the non-linear nature of delivery times.
- **Classification:** LightGBM was selected for its ROC-AUC. We intentionally selected a custom threshold (0.3) to prioritize Recall (catching late orders).
- **NLP:** Linear SVM was selected over Naive Bayes due to its superior Macro F1-Score on the imbalanced text data.