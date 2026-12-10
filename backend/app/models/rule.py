from sqlalchemy import Boolean, ForeignKey, Integer, JSON, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.models.base import TimestampMixin


class ClassifyRule(Base, TimestampMixin):
    """L1 规则引擎表（优先级 + strict + stop_processing 短路）。"""

    __tablename__ = "classify_rules"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    priority: Mapped[int] = mapped_column(Integer, default=100, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(128), nullable=False)
    conditions: Mapped[list[dict]] = mapped_column(JSON, default=list, nullable=False)
    target_category_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("categories.id", ondelete="CASCADE"), nullable=False
    )
    strict: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    stop_processing: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    hit_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    enabled: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
