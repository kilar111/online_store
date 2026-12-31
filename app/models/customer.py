from dataclasses import dataclass

from app.models.base_entity import BaseEntity


@dataclass
class Customer(BaseEntity):
    full_name: str
    email: str
    contact_number: str
    delivery_address: str
