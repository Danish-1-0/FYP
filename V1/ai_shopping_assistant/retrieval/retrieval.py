import json
from sklearn.metrics.pairwise import cosine_similarity

def load_products(path="data/products.json"):
    with open(path) as f:
        return json.load(f)

def retrieve_candidates(query, vectorizer, product_vectors, products, k=5):
    query_vector = vectorizer.transform([query])
    similarities = cosine_similarity(query_vector, product_vectors)[0]

    top_indices = similarities.argsort()[-k:][::-1]

    return [
        {
            "product": products[i],
            "score": float(similarities[i])
        }
        for i in top_indices
    ]
