import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,confusion_matrix
from sklearn.linear_model import LogisticRegression

url="https://raw.githubusercontent.com/GrandmaCan/ML/main/Resgression/Salary_Data.csv"
df=pd.read_csv(url)

df['HighEarner'] = (df['Salary'] > 70).astype(int)
x=df[["YearsExperience"]].values
y=df["HighEarner"].values

train_x, test_x, train_y, test_y = train_test_split(x, y, test_size=0.2, random_state=42)

model = LogisticRegression()
model.fit(train_x, train_y)
predictions = model.predict(test_x)

print("Predictions:", predictions)
print("Actuals:    ", test_y)
test=accuracy_score(test_y, predictions)
print(f"Test Accuracy: {test:.2f}")
cm = confusion_matrix(test_y, predictions)
print("\nConfusion Matrix:" )
print(cm)
tn, fp, fn, tp = cm.ravel()
print(f"\nTrue Negatives:  {tn} (correctly said low earner)")
print(f"False Positives: {fp} (wrongly said high earner)")
print(f"False Negatives: {fn} (missed a high earner)")
print(f"True Positives:  {tp} (correctly said high earner)")

from sklearn.metrics import precision_score, recall_score, f1_score

precision = precision_score(test_y, predictions)
recall = recall_score(test_y, predictions)
f1 = f1_score(test_y, predictions)

print(f"Precision: {precision:.2f}")
print(f"Recall:    {recall:.2f}")
print(f"F1 Score:  {f1:.2f}")
print(f"Accuracy:  {accuracy_score(test_y, predictions):.2f}")