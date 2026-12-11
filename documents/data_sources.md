# Data Sources & Acquisition

- **Dataset Name:** Brazilian E-Commerce Public Dataset by Olist
- **Kaggle URL:** [https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- **Download Date:** [Insert Date, e.g., 2023-10-25]
- **License:** CC BY-NC-SA 4.0 (Non-commercial use).
- **Files Used:** 9 CSV files including Orders, Customers, Order Items, Payments, Reviews, Products, Sellers, Geolocation, and Category Translation.

**Data Ingestion:**
The raw data is stored in `data/raw/olist/`. All scripts in `src/data/` load from this directory. Raw data and Kaggle credentials are excluded from Git via `.gitignore` to comply with security best practices.