import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

url = "https://raw.githubusercontent.com/manishanker/stats_ml_jun2020/master/datasets_737503_1278636_heart.csv"
df = pd.read_csv(url)

X = df.drop('target', axis=1).values
y = df['target'].values

Scaler = StandardScaler()
train_X_scaled = Scaler.fit_transform(X)

# model = KMeans(n_clusters=2, random_state=42)
# model.fit(train_X_scaled)
errors = []

for k in range(1, 11):
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(train_X_scaled)
    errors.append(kmeans.inertia_)
    print(f"K={k:2d} → Error: {kmeans.inertia_:.2f}")
# cluster_labels = model.labels_

# print("Cluster assignments (first 20):", cluster_labels[:20])
# print("Actual labels (first 20):      ", y[:20])

# print("--- What's in each cluster? ---")
# for cluster_id in range(2):
#     actual_labels = y[cluster_labels == cluster_id]
#     disease_count = np.sum(actual_labels == 1)
#     healthy_count = np.sum(actual_labels == 0)
#     print(f"Cluster {cluster_id}: {disease_count} disease, {healthy_count} healthy")