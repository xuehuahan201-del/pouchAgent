from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class TransactionCreate(BaseModel):
    book_id: int
    category_id: int | None = None
    merchant_name: str = Field(default="", max_length=128)
    amount_cent: int = Field(gt=0, description="金额（单位：分，必须为正整数）")
    direction: Literal["expense", "income", "transfer"] = "expense"
    occurred_at: datetime
    source: Literal["manual", "ai", "import"] = "manual"
    classify_source: Literal["L1", "L2", "L3", "manual"] = "manual"
    note: str | None = Field(default=None, max_length=500)
    budgeted: bool = True


class TransactionUpdate(BaseModel):
    book_id: int | None = None
    category_id: int | None = None
    merchant_name: str | None = Field(default=None, max_length=128)
    amount_cent: int | None = Field(default=None, gt=0)
    direction: Literal["expense", "income", "transfer"] | None = None
    occurred_at: datetime | None = None
    note: str | None = Field(default=None, max_length=500)
    budgeted: bool | None = None


class TransactionRes(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    book_id: int
    category_id: int | None
    category_path: str
    merchant_id: int | None
    merchant_name: str
    amount_cent: int
    direction: str
    occurred_at: datetime
    source: str
    classify_source: str
    note: str | None
    budgeted: bool
    created_at: datetime


class TransactionSummaryRes(BaseModel):
    income_cent: int
    expense_cent: int
    balance_cent: int
    tx_count: int
    daily_avg_cent: int


class TransactionListRes(BaseModel):
    total: int
    page: int
    page_size: int
    summary: TransactionSummaryRes
    items: list[TransactionRes]
