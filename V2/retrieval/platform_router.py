from retrieval.daraz_scraper import scrape_daraz
from retrieval.amazon_scraper import scrape_amazon

def fetch_products(parsed_intent: dict, platforms=["daraz", "amazon"]):

    all_products = []

    if "daraz" in platforms:
        try:
            daraz_products = scrape_daraz(parsed_intent)
            all_products.extend(daraz_products)
        except Exception as e:
            print(f"[Error] Daraz scraping failed: {e}")

    if "amazon" in platforms:
        try:
            amazon_products = scrape_amazon(parsed_intent)
            all_products.extend(amazon_products)
        except Exception as e:
            print(f"[Error] Amazon scraping failed: {e}")

    return all_products
