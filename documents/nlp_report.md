# NLP Sentiment Analysis Report

## 1. Text Preprocessing Strategy
- **Preserving Negation:** We explicitly preserved negation words (e.g., "não", "nunca") in Portuguese, as removing them completely flips the sentiment of the text.
- **Stemming:** Used the NLTK `RSLPStemmer` (Portuguese).
- **Vectorization:** TF-IDF with `ngram_range=(1,2)` to capture phrases like "não gostei".

## 2. Model Comparison
| Algorithm | Accuracy | Macro F1 | Notes |
| :--- | :--- | :--- | :--- |
| **Linear SVM** | **~83%** | **~0.65** | **Selected Model.** Fast, handles high-dimensional TF-IDF well. |
| Logistic Regression | ~82% | ~0.63 | Very interpretable coefficients. |
| Multinomial Naive Bayes | ~78% | ~0.52 | Struggles with the minority "Neutral" class. |

## 3. Limitations
NER (Named Entity Recognition) was demonstrated using spaCy but yields limited results on short product reviews (e.g., "Chegou rápido"), as there are rarely named entities (People/Organizations) present.