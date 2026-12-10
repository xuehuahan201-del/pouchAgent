from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class CategoryCreate(BaseModel):
    parent_id: int | None = None
    name: str = Field(min_length=1, max_length=64)
    direction: Literal["expense", "income"] = "expense"
    icon: str = Field(default="more", max_length=32)
    color: str = Field(default="#F29A38", max_length=16)
    budgeted: bool = True
    enabled: bool = True
    sort_order: int = 0


class CategoryUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=64)
    icon: str | None = Field(default=None, max_length=32)
    color: str | None = Field(default=None, max_length=16)
    budgeted: bool | None = None
    enabled: bool | None = None
    sort_order: int | None = None


class CategoryRes(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    parent_id: int | None
    name: str
    direction: str
    icon: str
    color: str
    budgeted: bool
    enabled: bool
    sort_order: int


class CategoryTreeNode(CategoryRes):
    children: list[CategoryRes] = Field(default_factory=list)
