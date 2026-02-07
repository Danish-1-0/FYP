import re
from typing import Optional, Dict


CURRENCY_SYMBOLS = {
    "$": "USD",
    "usd": "USD",
    "rs": "PKR",
    "pkr": "PKR",
    "₹": "INR",
    "eur": "EUR",
    "€": "EUR",
    "gbp": "GBP",
    "£": "GBP"
}

RANGE_KEYWORDS = ["to", "-", "–", "—"]
MAX_KEYWORDS = ["under", "below", "less than", "upto", "up to", "max"]


def _detect_currency(text: str) -> Optional[str]:
    text_lower = text.lower()
    for symbol, currency in CURRENCY_SYMBOLS.items():
        if symbol in text_lower:
            return currency
    return None


def _extract_numbers(text: str) -> list[int]:
    text = text.replace(",", "")
    return [int(n) for n in re.findall(r"\d+", text)]


def normalize_price(raw_price: str) -> Optional[Dict]:


    if not raw_price or not isinstance(raw_price, str):
        return None

    text = raw_price.lower().strip()
    currency = _detect_currency(text)
    numbers = _extract_numbers(text)

    if not numbers:
        return None

    if any(k in text for k in RANGE_KEYWORDS) and len(numbers) >= 2:
        return {
            "min": min(numbers),
            "max": max(numbers),
            "currency": currency
        }

    #constraints / discounts
    if any(k in text for k in MAX_KEYWORDS):
        return {
            "max": numbers[0],
            "currency": currency
        }

    
    return {
        "value": numbers[0],
        "currency": currency
    }
