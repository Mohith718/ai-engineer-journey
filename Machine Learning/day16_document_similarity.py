import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors

documents = [
    "How to book a hotel room online",
    "Cancel my hotel reservation immediately",
    "What is the check-in time at the hotel",
    "I need to change my booking dates",
    "How to get a refund for cancelled booking",
    "Where is the nearest restaurant",
    "What breakfast options are available",
    "Is there a swimming pool in the hotel",
    "How to request extra pillows and blankets",
    "What is the checkout time",
    "I want to extend my stay for two more nights",
    "How to connect to the hotel wifi",
    "Is parking available at the hotel",
    "I need a taxi to the airport",
    "What are the room service menu options"
]

print(f"Total documents: {len(documents)}")
for i, doc in enumerate(documents):
    print(f"  Doc {i}: {doc}")

vectorizer = TfidfVectorizer()
doc_vectors = vectorizer.fit_transform(documents)

print(f"Document vectors shape: {doc_vectors.shape}")
print(f"Vocabulary size: {len(vectorizer.get_feature_names_out())}")
print(f"\nSome words in vocabulary: {list(vectorizer.get_feature_names_out()[:10])}")

search_engine = NearestNeighbors(n_neighbors=3, metric='cosine')
search_engine.fit(doc_vectors)

query = "I want to cancel my booking"

query_vector = vectorizer.transform([query])
distances, indices = search_engine.kneighbors(query_vector)

print(f"Query: '{query}'")
print(f"\nTop 3 most similar documents:")
for rank, (idx, dist) in enumerate(zip(indices[0], distances[0])):
    similarity = 1 - dist
    print(f"  {rank+1}. [{similarity:.2%} similar] {documents[idx]}")

test_queries = [
    "what time can I check in",
    "is there food available",
    "how do I get internet access",
    "I need to book a room"
]

for query in test_queries:
    query_vector = vectorizer.transform([query])
    distances, indices = search_engine.kneighbors(query_vector)
    
    print(f"\nQuery: '{query}'")
    for rank, (idx, dist) in enumerate(zip(indices[0], distances[0])):
        similarity = 1 - dist
        print(f"  {rank+1}. [{similarity:.2%}] {documents[idx]}")