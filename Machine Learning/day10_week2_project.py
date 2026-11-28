import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

url = "https://raw.githubusercontent.com/manishanker/stats_ml_jun2020/master/datasets_737503_1278636_heart.csv"
read_data = pd.read_csv(url)

print("First 5 rows of the dataset:")
print(read_data.head())
print("\nDataset information:")
print(read_data.info())
print("\nshape of the dataset:", read_data.shape)

print("\n target variable distribution:")
print(read_data['target'].value_counts())

x=read_data.drop('target', axis=1).values
y=read_data['target'].values

train_x, test_x, train_y, test_y = train_test_split(x, y, test_size=0.2, random_state=42)
print(f"Training: {len(train_x)}, Testing: {len(test_x)}")

scaler_standard = StandardScaler()
train_x_standard = scaler_standard.fit_transform(train_x)
test_x_standard = scaler_standard.transform(test_x)

print("\nBefore scaling (first row):", train_x[0].round(1))
print("After scaling (first row):", train_x_standard[0].round(2))

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix,precision_score, recall_score, f1_score

model = LogisticRegression()
fit_model = model.fit(train_x_standard, train_y)
predictions = model.predict(test_x_standard)

print("\nConfusion Matrix:")
cm=confusion_matrix(test_y, predictions)

tn, fp, fn, tp = cm.ravel()
print(f"\nTN: {tn}  FP: {fp}")
print(f"FN: {fn}  TP: {tp}")

print(f"\nAccuracy: {accuracy_score(test_y, predictions):.2f}")
print(f"Precision: {precision_score(test_y, predictions):.2f}")
print(f"Recall: {recall_score(test_y, predictions):.2f}")
print(f"F1 Score: {f1_score(test_y, predictions):.2f}")

from sklearn.model_selection import cross_val_score

scores = cross_val_score(LogisticRegression(), scaler_standard.fit_transform(x), y, cv=5)
print(f"Cross-val scores: {scores.round(2)}")
print(f"Average: {scores.mean():.2f}")
print(f"Std: {scores.std():.2f}")