import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

cities = ['Hyderabad', 'Bangalore', 'Chennai', 'Hyderabad', 'Chennai', 'Bangalore']

le = LabelEncoder()
encoded = le.fit_transform(cities)

print("Original:", cities)
print("Encoded: ", encoded)
print("Mapping:", dict(zip(le.classes_, range(len(le.classes_)))))

from sklearn.preprocessing import OneHotEncoder

cities_array = np.array(cities).reshape(-1, 1)

ohe = OneHotEncoder(sparse_output=False)
encoded_onehot = ohe.fit_transform(cities_array)

print("Original:", cities)
print("\nOne-Hot Encoded:")
print("Columns:", ohe.categories_[0])
print(encoded_onehot.astype(int))

# Simulating what a tokenizer does
vocabulary = {
    "how": 0,
    "do": 1,
    "I": 2,
    "book": 3,
    "a": 4,
    "hotel": 5,
    "room": 6,
    "cancel": 7,
    "my": 8,
    "reservation": 9
}

sentence = "how do I book a hotel room"
tokens = [vocabulary[word] for word in sentence.split()]
print(f"Sentence: '{sentence}'")
print(f"Tokens:   {tokens}")

print("--- Label Encoding (what tokenizers do) ---")
print(f"'how'   → {vocabulary['how']}")
print(f"'book'  → {vocabulary['book']}")
print(f"'cancel'→ {vocabulary['cancel']}")

print("\n--- One-Hot (too expensive for 50K vocabulary) ---")
print(f"'how'   → [1, 0, 0, 0, 0, 0, 0, 0, 0, 0]  (10 numbers for 10 words)")
print(f"Imagine this with 50,000 words... impossible")

print("\n--- Embeddings (what LLMs actually use) ---")
print(f"'how'   → [0.12, -0.45, 0.78, ... 1536 numbers]")
print(f"'book'  → [0.34, -0.12, 0.56, ... 1536 numbers]")
print(f"Similar meaning = similar numbers")