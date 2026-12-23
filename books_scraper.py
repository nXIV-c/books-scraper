"""Scrape book titles, prices and ratings from books.toscrape.com into Excel."""

import time

import requests
from bs4 import BeautifulSoup
from openpyxl import Workbook
from openpyxl.styles import Font

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
PAGES = 50  # the site has 50 pages
DELAY_SECONDS = 1  # be polite: pause between requests
ATTEMPTS = 3  # tries per page before giving up
EXPECTED_BOOKS = 1000  # the site lists 1,000 books

def parse_card(card):
    """Return [title, price, rating] for one book card."""
    title = card.select_one("h3 a")["title"]
    price = float(card.select_one("p.price_color").text.replace("£", ""))
    rating = RATINGS[card.select_one("p.star-rating")["class"][1]]
    return [title, price, rating]


def fetch_page(number):
    """Download one catalogue page (with retries) and return its book cards."""
    url = BASE_URL.format(number)
    for attempt in range(1, ATTEMPTS + 1):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            break
        except requests.RequestException as error:
            print(f"Page {number}, attempt {attempt} failed: {error}")
            if attempt == ATTEMPTS:
                raise
            time.sleep(attempt * 2)  # wait longer after each failure
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "lxml")
    return soup.select("article.product_pod")


def save_workbook(wb, ws):
    """Format the sheet and save the file."""
    for cell in ws[1]:
        cell.font = Font(bold=True)
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    ws.column_dimensions["A"].width = 60
    ws.column_dimensions["B"].width = 14
    ws.column_dimensions["C"].width = 10
    wb.save("books_all.xlsx")
        
    rows = ws.max_row - 1
    print("Saved: books_all.xlsx, data rows:", rows)
    if rows != EXPECTED_BOOKS:
        print(f"WARNING: expected {EXPECTED_BOOKS} books, got {rows}")


def main():
    wb = Workbook()
    ws = wb.active
    ws.title = "Books"
    ws.append(["Title", "Price (GBP)", "Rating"])

    try:
        for number in range(1, PAGES + 1):
            cards = fetch_page(number)
            print(f"Page {number}: found {len(cards)} books")
            for card in cards:
                ws.append(parse_card(card))
            time.sleep(DELAY_SECONDS)
    finally:
        save_workbook(wb, ws)  # runs even if an error happened above


if __name__ == "__main__":
    main()