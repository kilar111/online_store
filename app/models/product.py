from dataclasses import dataclass
from decimal import Decimal

from app.models.base_entity import BaseEntity


@dataclass
class Product(BaseEntity):
    name: str
    description: str | None
    price: Decimal
    stock_quantity: int
    category_id: int
