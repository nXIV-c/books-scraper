from bs4 import BeautifulSoup

from books_scraper import parse_card


def make_card(title="Test Book", price="£12.50", rating="Three"):
    html = (
        '<article class="product_pod">'
        f'<p class="star-rating {rating}"></p>'
        f'<h3><a href="x.html" title="{title}">{title[:10]}...</a></h3>'
        f'<div class="product_price"><p class="price_color">{price}</p></div>'
        "</article>"
    )
    soup = BeautifulSoup(html, "lxml")
    return soup.select_one("article.product_pod")


def test_parse_card_returns_title_price_and_rating():
    assert parse_card(make_card()) == ["Test Book", 12.5, 3]


def test_rating_word_is_converted_to_number():
    assert parse_card(make_card(rating="Five"))[2] == 5


def test_price_is_a_number_not_text():
    price = parse_card(make_card(price="£51.77"))[1]
    assert price == 51.77
    assert isinstance(price, float)
