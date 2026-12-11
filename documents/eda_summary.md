# Executive EDA Summary

## 1. Time Series & Sales Trends
- **Growth:** The platform experienced rapid growth from early 2017 to mid-2018.
- **Seasonality:** There is a massive spike in order volume and revenue in **November 2017** (Black Friday), which should be treated as an anomaly or a specific seasonal feature.

## 2. Delivery Performance
- **Delivery Time:** The median delivery time is roughly 10-12 days. 
- **Late Deliveries:** Only about **7.5%** of delivered orders arrive after the estimated delivery date. This indicates the model will face a class imbalance problem.

## 3. Customer Behavior
- **Retention:** The platform has a severe retention issue. Over **97%** of unique customers only ever make a single purchase.
- **Geography:** The customer base is heavily concentrated in the Southeast of Brazil, particularly São Paulo (SP).

## 4. Review Intelligence
- **Satisfaction:** The dataset is heavily skewed towards 5-star reviews. Over **58%** of reviews do not contain a written message.
- **Key Driver:** There is a very strong negative correlation between **delivery duration** and **review score**.