"""
scraper.py -- books.toscrape.com сайтынан санаттар бойынша скрейпинг.
Әр санаттың бетінен кітаптарды жинайды.
~15 санат x 1-2 бет = ~20-30 сұраныс (10-20 секунд).
"""

import requests
from bs4 import BeautifulSoup

BASE = "https://books.toscrape.com/"
HEADERS = {"User-Agent": "Mozilla/5.0"}
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

# Санаттар мен олардың URL-дері (сайттан алынған)
CATEGORIES = {
    "Mystery":            "catalogue/category/books/mystery_3/",
    "Classics":           "catalogue/category/books/classics_6/",
    "Romance":            "catalogue/category/books/romance_8/",
    "Fiction":            "catalogue/category/books/fiction_10/",
    "Nonfiction":         "catalogue/category/books/nonfiction_13/",
    "Science Fiction":    "catalogue/category/books/science-fiction_16/",
    "Fantasy":            "catalogue/category/books/fantasy_19/",
    "Young Adult":        "catalogue/category/books/young-adult_21/",
    "Science":            "catalogue/category/books/science_22/",
    "History":            "catalogue/category/books/history_32/",
    "Horror":             "catalogue/category/books/horror_31/",
    "Humor":              "catalogue/category/books/humor_30/",
    "Biography":          "catalogue/category/books/biography_36/",
    "Thriller":           "catalogue/category/books/thriller_37/",
    "Poetry":             "catalogue/category/books/poetry_23/",
}


def scrape_category_page(url, genre):
    """Бір беттегі кітаптарды жинайды."""
    resp = requests.get(url, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    books = []
    for card in soup.select("article.product_pod"):
        title = card.h3.a["title"]
        price_text = card.select_one("p.price_color").text
        price = float(price_text.replace("£", "").replace("Â", "").strip())
        rating_word = card.select_one("p.star-rating")["class"][1]
        books.append({
            "title": title,
            "price": price,
            "rating": RATING_MAP.get(rating_word, 0),
            "genre": genre,
        })

    # Келесі бет бар ма?
    next_btn = soup.select_one("li.next a")
    next_url = None
    if next_btn:
        next_url = url.rsplit("/", 1)[0] + "/" + next_btn["href"]
    return books, next_url


def scrape_all(max_pages_per_cat=2):
    """Барлық санаттарды скрейпинг жасайды."""
    all_books = []
    print(f"Скрейпинг: {len(CATEGORIES)} санат...")

    for genre, path in CATEGORIES.items():
        url = BASE + path
        cat_books = []
        for page in range(max_pages_per_cat):
            if url is None:
                break
            try:
                books, next_url = scrape_category_page(url, genre)
                cat_books.extend(books)
                url = next_url
            except Exception as e:
                print(f"  {genre}: ҚАТЕ -- {e}")
                break
        all_books.extend(cat_books)
        print(f"  {genre:18s} -> {len(cat_books)} кітап")

    print(f"Дайын: {len(all_books)} кітап, {len(CATEGORIES)} санат.")
    return all_books