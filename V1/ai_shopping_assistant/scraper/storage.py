import json
from pathlib import Path

def save_products(products, path="data/products.json"):
    Path("data").mkdir(exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(products, f, indent=2)
