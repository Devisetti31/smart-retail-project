# Customer Segmentation & Dimensionality Reduction

## 1. Preprocessing
- Applied `np.log1p` to Monetary, Freight, and Recency to reduce right-skew.
- Applied `StandardScaler` so features contribute equally to Euclidean distance.

## 2. Clustering Results
- **K-Means:** Elbow method and Silhouette Score (peaked at 0.25) indicated **K=4**.
- **Hierarchical:** Dendrogram confirmed a 4-cluster split.
- **DBSCAN:** Identified 1 massive cluster and thousands of noise points, showing customer behavior is a continuous spectrum rather than distinct density islands.

## 3. Segment Profiles (K=4)
1. **One-Time Shoppers:** High recency, low spend (90% of users). *Action: Retention campaigns.*
2. **Loyalists:** Recent, high frequency. *Action: VIP programs.*
3. **High Rollers:** Very high monetary value. *Action: White-glove support.*
4. **Unhappy Explorers:** Low review scores, high diversity. *Action: Customer service intervention.*

## 4. Dimensionality Reduction
- **PCA:** Reduced 8 dimensions to 3 (95% variance). Used for 2D visualization.
- **t-SNE:** Used only for visual exploration. Not used as a prediction feature because axes are not interpretable and lack global structure.
- **SVD:** Used as a matrix-factorization demonstration.