
import requests

from bs4 import BeautifulSoup
from urllib.parse import urljoin

from app.config import settings


BASE_URL = "https://books.toscrape.com/"


RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}


def scrape_products():

    products = []

    page_url = BASE_URL

    session = requests.Session()

    session.headers.update({
        "User-Agent": "DataHarvest educational scraper"
    })

    while page_url:

        response = session.get(
            page_url,
            timeout=settings.REQUEST_TIMEOUT
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        books = soup.find_all(
            "article",
            class_="product_pod"
        )

        for book in books:

            title = book.h3.a["title"]

            relative_url = book.h3.a["href"]

            product_url = urljoin(
                page_url,
                relative_url
            )

            price_text = book.find(
                "p",
                class_="price_color"
            ).get_text(strip=True)

            price_text = price_text.replace(
                "Â",
                ""
            ).replace(
                "£",
                ""
            )

            price = float(price_text)

            availability = book.find(
                "p",
                class_="instock availability"
            ).get_text(strip=True)

            rating_element = book.find(
                "p",
                class_="star-rating"
            )

            rating_class = rating_element["class"][1]

            rating = RATING_MAP.get(rating_class)

            products.append({

                "name": title,

                "product_url": product_url,

                "price": price,

                "currency": "GBP",

                "availability": availability,

                "rating": rating

            })

        next_button = soup.find(
            "li",
            class_="next"
        )

        if next_button:

            next_url = next_button.a["href"]

            page_url = urljoin(
                page_url,
                next_url
            )

        else:

            page_url = None

    session.close()

    return products
