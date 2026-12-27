
from sqlalchemy.orm import Session

from app.models.product import Product, PriceHistory
from app.models.data_source import DataSource

from app.services.data_quality import validate_product


SOURCE_URL = "https://books.toscrape.com/"


def save_products(db: Session, scraped_products):

    saved_count = 0
    skipped_count = 0
    changed_count = 0

    source = db.query(DataSource).filter(
        DataSource.base_url == SOURCE_URL
    ).first()

    if not source:

        source = DataSource(
            name="Books to Scrape",
            base_url=SOURCE_URL,
            source_type="website"
        )

        db.add(source)
        db.flush()

    for item in scraped_products:

        validation = validate_product(item)

        if not validation["is_valid"]:

            skipped_count += 1
            continue

        product = db.query(Product).filter(
            Product.product_url == item["product_url"]
        ).first()

        if not product:

            product = Product(
                name=item["name"],
                product_url=item["product_url"],
                source_id=source.id,
                current_price=item["price"],
                currency=item["currency"],
                availability=item["availability"],
                rating=item["rating"]
            )

            db.add(product)
            db.flush()

            history = PriceHistory(
                product_id=product.id,
                price=item["price"],
                currency=item["currency"]
            )

            db.add(history)

            saved_count += 1

        else:

            product.name = item["name"]
            product.availability = item["availability"]
            product.rating = item["rating"]

            if (
                product.current_price != item["price"]
                or product.currency != item["currency"]
            ):

                product.current_price = item["price"]
                product.currency = item["currency"]

                history = PriceHistory(
                    product_id=product.id,
                    price=item["price"],
                    currency=item["currency"]
                )

                db.add(history)

                changed_count += 1

    db.commit()

    return {
        "total_collected": len(scraped_products),
        "new_products": saved_count,
        "price_changes": changed_count,
        "skipped_products": skipped_count
    }
