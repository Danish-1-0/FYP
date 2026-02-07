def clean_title(title: str) -> str:
    if not title:
        return ""
    return " ".join(title.lower().strip().split())


def remove_duplicates(products: list) -> list:
    if not products:
        return []

    seen = set()
    unique = []

    for prod in products:
        title = clean_title(prod.get("title", ""))
        platform = prod.get("platform", "unknown")
        key = (title, platform)

        if key not in seen:
            seen.add(key)
            unique.append(prod)

    return unique
