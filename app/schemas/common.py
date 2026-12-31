from typing import Annotated
from pydantic import BaseModel, ConfigDict, Field

Id = Annotated[int, Field(gt=0, le=2147483647)]
PositiveInt = Annotated[int, Field(strict=True, gt=0, le=2147483647)]


class Request(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
