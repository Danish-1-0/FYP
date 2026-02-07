from retrieval.daraz_scraper import scrape_daraz
from retrieval.amazon_scraper import scrape_amazon
from typing import List, Dict

def fetch_products(parsed_intent: Dict, platforms: List[str] = ["daraz", "amazon"]) -> List[Dict]:
    all_products = []

    for platform in platforms:
        try:
            if platform.lower() == "daraz":
                products = scrape_daraz(parsed_intent)
            elif platform.lower() == "amazon":
                products = scrape_amazon(parsed_intent)
            else:
                print(f"[Warning] Platform '{platform}' not recognized.")
                continue

            if products:
                all_products.extend(products)

        except Exception as e:
            print(f"[Error] {platform.capitalize()} scraping failed: {e}")

    return all_products
