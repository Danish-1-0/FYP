from fetcher import fetch_page
from parser import parse_html, extract_products
from cleaner import clean_product
from storage import save_products

URL = "https://www.daraz.pk/catalog/?spm=a2a0e.tm80335142.search.3.62aa4076pJw2Kb&q=headphones&_keyori=ss&clickTrackInfo=abId--379294__textId--5171084957106520975__score--63899.0__pvid--77006196-94d8-4fb5-b9a5-96695a9d5ed7__matchType--1__matchList--1__listNo--1__inputQuery--head__srcQuery--headphones__spellQuery--headphones__ctrScore--0.0__cvrScore--0.0&from=suggest_normal&sugg=headphones_1_1https://www.daraz.pk/catalog/?spm=a2a0e.tm80335142.search.3.62aa4076pJw2Kb&q=headphones&_keyori=ss&clickTrackInfo=abId--379294__textId--5171084957106520975__score--63899.0__pvid--77006196-94d8-4fb5-b9a5-96695a9d5ed7__matchType--1__matchList--1__listNo--1__inputQuery--head__srcQuery--headphones__spellQuery--headphones__ctrScore--0.0__cvrScore--0.0&from=suggest_normal&sugg=headphones_1_1"

html = fetch_page(URL)
soup = parse_html(html)

raw_products = extract_products(soup)
cleaned_products = [clean_product(p) for p in raw_products]

save_products(cleaned_products)

print(f"Saved {len(cleaned_products)} products")
