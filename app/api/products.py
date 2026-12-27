
from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.database import get_db

from app.models.product import Product

from app.schemas.product import ProductResponse

from app.scrapers.product_scraper import scrape_products

from app.services.product_service import save_products


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post("/scrape")
def run_scraper(db: Session = Depends(get_db)):

    try:

        scraped_products = scrape_products()

        result = save_products(
            db,
            scraped_products
        )

        return {
            "message": "Data collection completed",
            "result": result
        }

    except Exception as error:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Data collection failed"
        )


@router.get("/", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):

    return db.query(Product).all()


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:

        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product
