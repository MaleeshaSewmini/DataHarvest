
def validate_product(product):

    errors = []

    if not product.get("name"):
        errors.append("Product name is missing")

    if not product.get("product_url"):
        errors.append("Product URL is missing")

    price = product.get("price")

    if price is None or price < 0:
        errors.append("Invalid product price")

    if product.get("currency") not in [
        "GBP",
        "USD",
        "LKR"
    ]:
        errors.append("Unsupported currency")

    rating = product.get("rating")

    if rating is not None and not 1 <= rating <= 5:
        errors.append("Invalid product rating")

    return {
        "is_valid": len(errors) == 0,
        "errors": errors
    }


def calculate_quality_score(product):

    fields = [
        "name",
        "product_url",
        "price",
        "currency",
        "availability",
        "rating"
    ]

    completed = sum(
        1 for field in fields
        if product.get(field) is not None
    )

    return round(
        completed / len(fields) * 100,
        2
    )
