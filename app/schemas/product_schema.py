from datetime import datetime
from decimal import Decimal
from pydantic import Field

from app.schemas.common import Request, PositiveInt


class ProductInput(Request):
    name: str = Field(min_length=2, max_length=150)
    description: str | None = Field(default=None, max_length=1000)
    price: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    stock_quantity: int = Field(strict=True, ge=0, le=2147483647)
    category_id: PositiveInt


class ProductResponse(ProductInput):
    id: int
    created_at: datetime
