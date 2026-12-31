from datetime import datetime
from pydantic import Field

from app.schemas.common import Request


class CategoryInput(Request):
    name: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=500)


class CategoryResponse(CategoryInput):
    id: int
    created_at: datetime
