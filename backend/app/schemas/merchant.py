from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class MerchantCreate(BaseModel):
    name: str = Field(min_length=1, max_length=128)
    aliases: list[str] = Field(default_factory=list)
    default_category_id: int | None = None
    source: Literal["auto", "manual"] = "manual"
    status: Literal["normal", "pending-merge"] = "normal"


class MerchantUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=128)
    aliases: list[str] | None = None
    default_category_id: int | None = None
    status: Literal["normal", "pending-merge"] | None = None


class MerchantMergeReq(BaseModel):
    target_id: int
    source_ids: list[int] = Field(min_length=1)


class MerchantRes(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    aliases: list[str]
    default_category_id: int | None
    default_category_path: str | None = None
    hit_count: int
    source: str
    status: str


class MerchantListRes(BaseModel):
    total: int
    page: int
    page_size: int
    items: list[MerchantRes]
