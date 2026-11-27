import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler, MinMaxScaler

url = "https://raw.githubusercontent.com/GrandmaCan/ML/main/Resgression/Salary_Data.csv"
read_data = pd.read_csv(url)
read_data['HighEarner'] = (read_data['Salary'] > 70).astype(int)

x = read_data[["YearsExperience"]].values
y = read_data["HighEarner"].values

train_x, test_x, train_y, test_y = train_test_split(x, y, test_size=0.2, random_state=42)

model = LogisticRegression()
fit_model = model.fit(train_x, train_y)
predictions = model.predict(test_x)

print(f"  Single split accuracy: {accuracy_score(test_y, predictions):.2f}")
# Perform cross-validation with 5 folds
scores = cross_val_score(model, x, y, cv=5)
print("Scores from each fold:", scores.round(2))
print(f"Average accuracy: {scores.mean():.2f}")
print(f"Standard deviation: {scores.std():.2f}")

# Feature Scaling

data = np.array([[25, 30000],
                 [30, 50000],
                 [35, 80000],
                 [40, 60000],
                 [45, 90000]])

print("Original data:")
print(data)

scaler_standard = StandardScaler()
data_standard = scaler_standard.fit_transform(data)
print("\nAfter Standardization:")
print(data_standard.round(2))

scaler_minmax = MinMaxScaler()
data_normalized = scaler_minmax.fit_transform(data)
print("\nAfter Normalization:")
print(data_normalized.round(2))