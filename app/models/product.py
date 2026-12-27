
from sqlalchemy import (
    Column, Integer, String, Float,
    DateTime, ForeignKey
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    product_url = Column(String(1000), unique=True, nullable=False)
    source_id = Column(
        Integer,
        ForeignKey("data_sources.id"),
        nullable=False
    )
    current_price = Column(Float, nullable=True)
    currency = Column(String(10), default="GBP")
    availability = Column(String(100), nullable=True)
    rating = Column(Float, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
    updated_at = Column(
        DateTime(timezone=True),
        onupdate=func.now()
    )

    source = relationship(
        "DataSource",
        back_populates="products"
    )

    price_history = relationship(
        "PriceHistory",
        back_populates="product",
        cascade="all, delete-orphan"
    )


class PriceHistory(Base):
    __tablename__ = "price_history"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(
        Integer,
        ForeignKey("products.id"),
        nullable=False
    )
    price = Column(Float, nullable=False)
    currency = Column(String(10), nullable=False)

    recorded_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    product = relationship(
        "Product",
        back_populates="price_history"
    )
