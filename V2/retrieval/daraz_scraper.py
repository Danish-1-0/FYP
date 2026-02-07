import time, re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager

SCROLL_PAUSE_TIME = 2
MAX_SCROLL_ATTEMPTS = 50

def build_search_url(parsed_intent: dict):
    query_parts = parsed_intent.get("features", [])
    if parsed_intent.get("category"):
        query_parts.insert(0, parsed_intent["category"])
    query = "+".join(query_parts)
    url = f"https://www.daraz.pk/catalog/?q={query}"
    return url

def scrape_daraz(parsed_intent: dict):
    url = build_search_url(parsed_intent)

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.set_page_load_timeout(60)
    driver.set_script_timeout(60)

    try:
        driver.get(url)
    except TimeoutException:
        print("Page load timed out, continuing...")

    
    last_height = driver.execute_script("return document.body.scrollHeight")
    scroll_attempts = 0

    while scroll_attempts < MAX_SCROLL_ATTEMPTS:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(SCROLL_PAUSE_TIME)
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            scroll_attempts += 1
        else:
            scroll_attempts = 0
            last_height = new_height

    
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div[data-qa-locator='product-item']"))
        )
    except TimeoutException:
        print("No products found.")
        driver.quit()
        return []

    product_cards = driver.find_elements(By.CSS_SELECTOR, "div[data-qa-locator='product-item']")
    products = []

    for card in product_cards:
        try:
            link_el = card.find_element(By.CSS_SELECTOR, "a")
            title = link_el.get_attribute("title") or link_el.text
            price_el = card.find_element(By.CSS_SELECTOR, "span[data-qa-locator='price-value']")
            price = price_el.text if price_el else "N/A"
            link = link_el.get_attribute("href")
            products.append({
                "title": title,
                "price": price,
                "platform": "daraz",
                "link": link
            })
        except Exception:
            continue

    driver.quit()
    return products
