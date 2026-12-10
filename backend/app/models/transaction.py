from datetime import datetime

from sqlalchemy import BigInteger, Boolean, DateTime, ForeignKey, Index, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.models.base import TimestampMixin


class Transaction(Base, TimestampMixin):
    """交易流水单表（不做复式记账）：金额以分为单位（BIGINT），支持软删除。"""

    __tablename__ = "transactions"
    __table_args__ = (
        Index("ix_tx_user_occurred", "user_id", "occurred_at"),
        Index("ix_tx_book_occurred", "book_id", "occurred_at"),
        Index("ix_tx_user_deleted", "user_id", "is_deleted"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    book_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("books.id", ondelete="CASCADE"), nullable=False
    )
    category_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("categories.id", ondelete="SET NULL"), index=True, nullable=True
    )
    merchant_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("merchants.id", ondelete="SET NULL"), index=True, nullable=True
    )
    merchant_name: Mapped[str] = mapped_column(String(128), default="", nullable=False)
    amount_cent: Mapped[int] = mapped_column(BigInteger, nullable=False)
    direction: Mapped[str] = mapped_column(
        String(16), default="expense", nullable=False
    )  # expense | income | transfer
    occurred_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    source: Mapped[str] = mapped_column(
        String(16), default="manual", nullable=False
    )  # manual | ai | import
    classify_source: Mapped[str] = mapped_column(
        String(16), default="manual", nullable=False
    )  # L1 | L2 | L3 | manual
    note: Mapped[str | None] = mapped_column(String(500), nullable=True)
    budgeted: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    is_deleted: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
