from preprocessing import preprocess_query
from vectorizer import build_vectorizer
from retrieval import load_products, retrieve_candidates

products = load_products()
vectorizer, product_vectors = build_vectorizer(products)

query = "cheap headphones for gym"
clean_query = preprocess_query(query)

candidates = retrieve_candidates(
    clean_query,
    vectorizer,
    product_vectors,
    products,
    k=3
)

for c in candidates:
    print(c["product"]["name"], "-", round(c["score"], 3))
