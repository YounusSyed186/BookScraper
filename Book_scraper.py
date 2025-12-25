import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_books():
    url = "http://books.toscrape.com/catalogue/category/books_1/index.html"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching URL: {url}\n{e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    products = soup.select("article.product_pod")

    if not products:
        print("⚠️ No products found on Books to Scrape.")
        return

    data = []
    for p in products[:10]:  # Scrape first 10 books
        try:
            title = p.h3.a["title"]
            price = p.select_one(".price_color").text
            link = "http://books.toscrape.com/catalogue/" + p.h3.a["href"]
            data.append([title, price, link])
        except Exception as e:
            print(f"⚠️ Skipping a book due to error: {e}")

    if data:
        df = pd.DataFrame(data, columns=["Title", "Price", "Link"])
        df.to_csv("books_products.csv", index=False)
        print(f"✅ Scraping completed. Saved {len(data)} books to books_products.csv")
    else:
        print("⚠️ No valid books scraped.")

# --- Run scraper ---
scrape_books()
