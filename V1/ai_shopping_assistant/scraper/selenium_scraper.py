import json
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager


# Configuration
URL = "https://www.daraz.pk/catalog/?q=headphones"
SCROLL_PAUSE_TIME = 3
MAX_SCROLL_ATTEMPTS = 100  
OUTPUT_FILE = "daraz_products.json"


# Selenium Setup
options = Options()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")
options.add_argument("--remote-debugging-port=9222")
options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

driver.set_page_load_timeout(60)
driver.set_script_timeout(60)



try:
    driver.get(URL)
except TimeoutException:
    print("Page load timed out, continuing anyway...")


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
        EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-qa-locator='product-item']"))
    )
except TimeoutException:
    print("No products found on page.")
    driver.quit()
    exit()

product_cards = driver.find_elements(By.CSS_SELECTOR, "div[data-qa-locator='product-item']")
products = []

for card in product_cards:
    try:
        title = card.text.split("\n")[0]
        price = card.text.split("\n")[1] if len(card.text.split("\n")) > 1 else "N/A"
        products.append({
            "title": title,
            "price": price,
            "platform": "daraz"
        })
    except Exception as e:
        continue

driver.quit()


with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print(f"Scraped {len(products)} products. Saved to {OUTPUT_FILE}")
