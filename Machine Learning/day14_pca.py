import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

url = "https://raw.githubusercontent.com/manishanker/stats_ml_jun2020/master/datasets_737503_1278636_heart.csv"
df = pd.read_csv(url)

X = df.drop('target', axis=1).values
y = df['target'].values

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("Original shape:", X_scaled.shape)

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

print("After PCA shape:", X_pca.shape)
print("\nFirst patient before PCA (13 numbers):")
print(X_scaled[0].round(2))
print("\nFirst patient after PCA (2 numbers):")
print(X_pca[0].round(2))
print(f"\nVariance explained by Component 1: {pca.explained_variance_ratio_[0]:.2%}")
print(f"Variance explained by Component 2: {pca.explained_variance_ratio_[1]:.2%}")
print(f"Total variance kept: {sum(pca.explained_variance_ratio_):.2%}")

pca_full = PCA(n_components=13)
pca_full.fit(X_scaled)

print("Variance explained by each component:")
total = 0
for i, var in enumerate(pca_full.explained_variance_ratio_):
    total += var
    print(f"  Component {i+1:2d}: {var:.2%}  (cumulative: {total:.2%})")

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Full 13 features
model_full = LogisticRegression()
model_full.fit(X_train, y_train)
acc_full = accuracy_score(y_test, model_full.predict(X_test))

# Compressed to 5 features
pca5 = PCA(n_components=5)
X_train_pca5 = pca5.fit_transform(X_train)
X_test_pca5 = pca5.transform(X_test)
model_pca5 = LogisticRegression()
model_pca5.fit(X_train_pca5, y_train)
acc_pca5 = accuracy_score(y_test, model_pca5.predict(X_test_pca5))

# Compressed to 2 features
pca2 = PCA(n_components=2)
X_train_pca2 = pca2.fit_transform(X_train)
X_test_pca2 = pca2.transform(X_test)
model_pca2 = LogisticRegression()
model_pca2.fit(X_train_pca2, y_train)
acc_pca2 = accuracy_score(y_test, model_pca2.predict(X_test_pca2))

print(f"13 features (original): {acc_full:.2f}")
print(f" 5 features (PCA):      {acc_pca5:.2f}")
print(f" 2 features (PCA):      {acc_pca2:.2f}")s