import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager

MAX_REVIEW_PAGES = 5  
SCROLL_PAUSE_TIME = 1.5

def init_driver():
    """
    Initialize headless Selenium driver
    """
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
    return driver

def scrape_amazon_reviews(driver, url):
    """
    Scrape Amazon product reviews.
    Returns list of review texts.
    """
    reviews = []
    try:
        driver.get(url)
    except TimeoutException:
        print("[Warning] Amazon product page load timed out")
        return reviews

    page = 1
    while page <= MAX_REVIEW_PAGES:
        time.sleep(SCROLL_PAUSE_TIME)
        try:
            WebDriverWait(driver, 5).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, "span.a-text-normal"))
            )
            review_elements = driver.find_elements(By.CSS_SELECTOR, "span.a-text-normal")
            for rev in review_elements:
                text = rev.text.strip()
                if text:
                    reviews.append(text)
        except TimeoutException:
            break

        
        try:
            next_btn = driver.find_element(By.CSS_SELECTOR, "li.a-last a")
            next_btn.click()
            page += 1
            time.sleep(SCROLL_PAUSE_TIME)
        except NoSuchElementException:
            break  

    return reviews

def scrape_daraz_reviews(driver, url):
    """
    Scrape Daraz product reviews.
    Returns list of review texts.
    """
    reviews = []
    try:
        driver.get(url)
    except TimeoutException:
        print("[Warning] Daraz product page load timed out")
        return reviews


    for _ in range(5):
        driver.execute_script("window.scrollBy(0, 1000);")
        time.sleep(SCROLL_PAUSE_TIME)

    try:
        review_elements = driver.find_elements(By.CSS_SELECTOR, "div[data-qa-locator='review-text']")
        for rev in review_elements:
            text = rev.text.strip()
            if text:
                reviews.append(text)
    except Exception:
        pass

    return reviews

def scrape_reviews(url: str, platform: str):
    driver = init_driver()
    try:
        if platform.lower() == "amazon":
            reviews = scrape_amazon_reviews(driver, url)
        elif platform.lower() == "daraz":
            reviews = scrape_daraz_reviews(driver, url)
        else:
            print(f"[Warning] Unknown platform '{platform}', skipping reviews")
            reviews = []
    finally:
        driver.quit()

    return reviews
