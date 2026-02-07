from query.parser import parse_query
from query.intent import extract_intent
from retrieval.platform_router import fetch_products
from normalization.clean import remove_duplicates
from normalization.product_attributes import extract_attributes
from normalization.price_normalizer import normalize_price


def main():
    user_query = input("Enter your shopping query: ").strip()
    if not user_query:
        print("Query cannot be empty.")
        return

    
    parsed_query = parse_query(user_query)
    intent = extract_intent(parsed_query)
    print("\nParsed intent:", intent)

    
    raw_products = fetch_products(intent, platforms=["daraz", "amazon"])
    if not raw_products:
        print("No products found for this query.")
        return

    
    normalized_products = []
    for prod in raw_products:
        clean_title = prod.get("title", "").strip()
        prod["title"] = clean_title
        prod["price"] = normalize_price(prod.get("raw_price"))
        prod["features"] = extract_attributes(clean_title)
        normalized_products.append(prod)

    
    unique_products = remove_duplicates(normalized_products)

    # 6️⃣ Display results
    print(f"\nFound {len(unique_products)} products:\n")
    for i, p in enumerate(unique_products, start=1):
        print(f"{i}. {p.get('title')}")
        print(f"   Price: {p.get('price')}")
        print(f"   Features: {p.get('features')}")
        print(f"   Platform: {p.get('platform')}")
        print(f"   URL: {p.get('url')}\n")


if __name__ == "__main__":
    main()
