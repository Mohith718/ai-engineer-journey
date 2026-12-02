import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report

url = "https://raw.githubusercontent.com/manishanker/stats_ml_jun2020/master/datasets_737503_1278636_heart.csv"
df = pd.read_csv(url)

X = df.drop('target', axis=1).values
y = df['target'].values

train_X, test_X, train_y, test_y = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
train_X_scaled = scaler.fit_transform(train_X)
test_X_scaled = scaler.transform(test_X)

model = KNeighborsClassifier(n_neighbors=5)
model.fit(train_X_scaled, train_y)

predictions = model.predict(test_X_scaled)

print("Accuracy:", accuracy_score(test_y, predictions))
print("\nClassification Report:\n", classification_report(test_y, predictions))

# Simulate what your RAG pipeline does
# A new patient (query) arrives
new_patient = test_X_scaled[0].reshape(1, -1)

# Find the 5 nearest neighbors
distances, indices = model.kneighbors(new_patient, n_neighbors=5)

print("New patient's actual label:", test_y[0])
print("\n5 nearest neighbors:")
for i in range(5):
    idx = indices[0][i]
    print(f"  Neighbor {i+1}: distance={distances[0][i]:.2f}, label={train_y[idx]}")