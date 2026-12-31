from datetime import datetime
import re
from pydantic import field_validator
from pydantic import Field

from app.schemas.common import Request


class CustomerInput(Request):
    full_name: str = Field(min_length=2, max_length=150)
    email: str = Field(max_length=254)
    contact_number: str = Field(pattern=r"^\+?[0-9]{7,15}$")
    delivery_address: str = Field(min_length=1, max_length=500)

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        value = value.lower()
        local, sep, domain = value.partition("@")
        label = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
        if (not sep or len(local) > 64 or ".." in local
                or local.startswith(".") or local.endswith(".")
                or not re.fullmatch(r"[a-z0-9._%+-]+", local)
                or not re.fullmatch(rf"(?:{label}\.)+[a-z]{{2,63}}", domain)):
            raise ValueError("Enter a valid email address")
        return value


class CustomerResponse(CustomerInput):
    id: int
    created_at: datetime
