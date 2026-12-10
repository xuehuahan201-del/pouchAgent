from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class BookCreate(BaseModel):
    name: str = Field(min_length=1, max_length=64)
    is_shared: bool = False


class BookUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=64)
    is_default: bool | None = None
    is_shared: bool | None = None
    sort_order: int | None = None


class BookRes(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    is_default: bool
    is_shared: bool
    sort_order: int
    tx_count: int = 0
    created_at: datetime
