from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class AdminUserRes(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    account: str
    nickname: str
    role: str
    status: str
    monthly_ai_quota: int
    tx_count: int = 0
    ai_call_count: int = 0
    created_at: datetime


class AdminUserUpdateReq(BaseModel):
    status: Literal["active", "quota-warning", "disabled"] | None = None
    monthly_ai_quota: int | None = Field(default=None, ge=0, le=100000)
    role: Literal["user", "admin"] | None = None


class AdminUserListRes(BaseModel):
    total: int
    page: int
    page_size: int
    items: list[AdminUserRes]
