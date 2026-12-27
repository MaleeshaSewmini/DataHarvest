
from pydantic import BaseModel, ConfigDict
from typing import Optional


class ProductResponse(BaseModel):

    id: int

    name: str

    product_url: str

    current_price: Optional[float] = None

    currency: str

    availability: Optional[str] = None

    rating: Optional[float] = None

    model_config = ConfigDict(
        from_attributes=True
    )
