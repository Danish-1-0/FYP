import time, re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager

#Config
SCROLL_PAUSE_TIME = 2
MAX_PAGES = 5  

def build_search_url(parsed_intent: dict):
    query_parts = parsed_intent.get("features", [])
    if parsed_intent.get("category"):
        query_parts.insert(0, parsed_intent["category"])
    query = "+".join(query_parts)
    return f"https://www.amazon.com/s?k={query}"

def scrape_amazon(parsed_intent: dict):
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

    products = []

    try:
        driver.get(url)
    except TimeoutException:
        print("[Warning] Amazon page load timed out, continuing...")

    page = 1
    while page <= MAX_PAGES:
        time.sleep(2)
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div.s-main-slot div.s-result-item"))
            )
        except TimeoutException:
            print(f"[Warning] No products found on page {page}")
            break

        items = driver.find_elements(By.CSS_SELECTOR, "div.s-main-slot div.s-result-item")

        for item in items:
            try:
                
                title_el = item.find_element(By.CSS_SELECTOR, "h2 a span")
                link_el = item.find_element(By.CSS_SELECTOR, "h2 a")
                title = title_el.text.strip()
                link = link_el.get_attribute("href")

                
                try:
                    price_whole = item.find_element(By.CSS_SELECTOR, "span.a-price-whole").text
                    price_frac = item.find_element(By.CSS_SELECTOR, "span.a-price-fraction").text
                    price = f"{price_whole}.{price_frac}"
                except NoSuchElementException:
                    price = "N/A"

                products.append({
                    "title": title,
                    "price": price,
                    "link": link,
                    "platform": "amazon"
                })
            except Exception:
                continue

        
        try:
            next_btn = driver.find_element(By.CSS_SELECTOR, "ul.a-pagination li.a-last a")
            next_btn.click()
            page += 1
            time.sleep(2)
        except Exception:
            break  

    driver.quit()
    return products
