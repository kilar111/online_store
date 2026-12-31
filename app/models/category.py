from dataclasses import dataclass

from app.models.base_entity import BaseEntity


@dataclass
class Category(BaseEntity):
    name: str
    description: str | None
