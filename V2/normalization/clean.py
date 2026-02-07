def clean_title(title: str):
    if not title:
        return ""
    return title.strip().lower()

def remove_duplicates(products: list):

    if not products:  
        return []

    seen = set()
    unique = []
    for prod in products:
        key = (clean_title(prod.get("title", "")), prod.get("platform"))
        if key not in seen:
            seen.add(key)
            unique.append(prod)
    return unique
