# Books Scraper

Scrapes the title, price and star rating of all 1,000 books from
[books.toscrape.com](https://books.toscrape.com/) (a sandbox site built for
scraping practice) and saves them to a formatted Excel file.

## Features

- Walks through all 50 catalogue pages
- Prices are stored as numbers; ratings are converted from words ("Three") to numbers (3)
- Polite: a 1-second pause between requests
- Retries a failed request up to 3 times, waiting longer after each failure
- Saves the data collected so far even if an error stops the run
- Formatted output: bold header, frozen first row, filter, column widths

## Requirements

Python 3.10 or newer (developed on 3.12).

## Installation and usage

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python books_scraper.py
```

## Output

`books_all.xlsx` with three columns: `Title`, `Price (GBP)`, `Rating` (1-5).

![Sample output](docs/sample-output.png)

## Configuration

Constants at the top of `books_scraper.py`:

| Name | Meaning | Default |
|---|---|---|
| `PAGES` | Number of catalogue pages to scrape | 50 |
| `DELAY_SECONDS` | Pause between requests | 1 |
| `ATTEMPTS` | Tries per page before giving up | 3 |

## Tests

```bash
pip install pytest
python -m pytest -v
```

The tests check how one book card is parsed (title, price as a number, rating word converted to 1-5). They use a small HTML sample, so they need no network.

## Notes

The target site exists for practicing web scraping. For any real website,
check its terms of service and `robots.txt`, prefer an official API when one
exists, and keep delays between requests.
