from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field, field_validator

from app.models.order import Status
from app.schemas.common import PositiveInt, Request


class ItemInput(Request):
    product_id: PositiveInt
    quantity: PositiveInt


class OrderInput(Request):
    customer_id: PositiveInt
    items: list[ItemInput] = Field(min_length=1, max_length=100)

    @field_validator("items")
    @classmethod
    def unique_products(cls, items):
        if len({item.product_id for item in items}) != len(items):
            raise ValueError("Combine quantities for the same product")
        return items


class StatusInput(Request):
    status: Status


class ItemResponse(ItemInput):
    id: int
    order_id: int
    unit_price: Decimal
    subtotal: Decimal


class OrderSummary(BaseModel):
    id: int
    customer_id: int
    order_date: datetime
    total_amount: Decimal
    status: Status


class OrderResponse(OrderSummary):
    items: list[ItemResponse]
