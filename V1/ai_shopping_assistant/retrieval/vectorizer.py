from sklearn.feature_extraction.text import TfidfVectorizer

def product_to_text(product):
    return f"{product['name']} {product['description']}"

def build_vectorizer(products):
    texts = [product_to_text(p) for p in products]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    product_vectors = vectorizer.fit_transform(texts)
    return vectorizer, product_vectors
