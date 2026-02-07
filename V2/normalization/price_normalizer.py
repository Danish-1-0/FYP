import re

def normalize_price(price_str):
    if not price_str or price_str.lower() == "n/a":
        return None

    price_clean = re.sub(r"(rs|usd|€|£|\$|\s|,)", "", price_str, flags=re.IGNORECASE)
    
    if not re.match(r"^\d+(\.\d+)?$", price_clean):
        return None

    return float(price_clean)
