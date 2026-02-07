def clean_product(product):
    return {
        "name": product["name"].strip(),
        "description": product["description"].lower(),
        "price": int("".join(filter(str.isdigit, product["price"])))
    }
