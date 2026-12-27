
from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from app.database import Base


class DataSource(Base):
    __tablename__ = "data_sources"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    base_url = Column(String(1000), unique=True, nullable=False)
    source_type = Column(String(50), default="website")
    is_active = Column(Boolean, default=True)

    products = relationship("Product", back_populates="source")
