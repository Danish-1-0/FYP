from bs4 import BeautifulSoup

def parse_html(html: str):
    return BeautifulSoup(html, "html.parser")


def extract_products(soup):
    products = []

    product_cards = soup.select(".product")  

    for card in product_cards:
        name = card.select_one(".product-title").get_text(strip=True)
        price = card.select_one(".price").get_text(strip=True)
        description = card.select_one(".description").get_text(strip=True)

        products.append({
            "name": name,
            "price": price,
            "description": description
        })

    return products
