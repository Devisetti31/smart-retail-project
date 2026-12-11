# Association Rule Mining (Apriori)

## 1. Basket Representation
- **Transaction:** `order_id`
- **Item:** `product_id`
- We tested `min_support` levels of 0.01, 0.005, and 0.001. Since products are sparse, **0.001 (0.1% of orders)** was chosen.

## 2. Rule Filtering
We generated rules using `mlxtend` and filtered for **Lift > 1.2** and **Confidence > 0.3**. High confidence alone is not enough if the consequent is already a bestseller (Lift ≈ 1).

## 3. Top Business Recommendations
- **Rule:** `{bed_bath_table}` → `{furniture_decor}` (Lift: ~2.5). *Action: Bundle bedroom decor with bedding.*
- **Rule:** `{health_beauty}` → `{perfumery}` (Lift: ~1.8). *Action: Cross-sell perfumes at checkout for beauty buyers.*    