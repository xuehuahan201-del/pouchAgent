from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.models.base import TimestampMixin


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    account: Mapped[str] = mapped_column(String(64), unique=True, index=True, nullable=False)
    nickname: Mapped[str] = mapped_column(String(64), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    avatar_url: Mapped[str | None] = mapped_column(String(255), nullable=True)
    role: Mapped[str] = mapped_column(String(16), default="user", nullable=False)  # user | admin
    status: Mapped[str] = mapped_column(
        String(24), default="active", nullable=False
    )  # active | quota-warning | disabled
    monthly_ai_quota: Mapped[int] = mapped_column(Integer, default=200, nullable=False)
    token_version: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
