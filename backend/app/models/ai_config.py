from sqlalchemy import Boolean, Float, Integer, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.models.base import TimestampMixin


class AiModelConfig(Base, TimestampMixin):
    __tablename__ = "ai_models"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    scene: Mapped[str] = mapped_column(String(24), unique=True, nullable=False)  # chat | vision | embedding
    model_id: Mapped[str] = mapped_column(String(128), nullable=False)
    base_url: Mapped[str] = mapped_column(
        String(255),
        default="https://dashscope.aliyuncs.com/compatible-mode/v1",
        nullable=False,
    )
    api_key_masked: Mapped[str] = mapped_column(String(64), default="", nullable=False)
    api_key_encrypted: Mapped[str | None] = mapped_column(String(512), nullable=True)
    temperature: Mapped[float] = mapped_column(Float, default=0.3, nullable=False)
    max_tokens: Mapped[int] = mapped_column(Integer, default=2048, nullable=False)
    batch_limit: Mapped[int | None] = mapped_column(Integer, nullable=True)
    timeout_sec: Mapped[int] = mapped_column(Integer, default=30, nullable=False)
    status: Mapped[str] = mapped_column(String(24), default="healthy", nullable=False)  # healthy | degraded


class PromptTemplate(Base, TimestampMixin):
    __tablename__ = "prompt_templates"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    scene: Mapped[str] = mapped_column(String(64), index=True, nullable=False)
    version: Mapped[str] = mapped_column(String(24), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    variables: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    accuracy_note: Mapped[str | None] = mapped_column(String(32), nullable=True)


class SystemParam(Base, TimestampMixin):
    __tablename__ = "system_params"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    param_key: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    param_value: Mapped[str] = mapped_column(String(255), nullable=False)
    value_type: Mapped[str] = mapped_column(String(16), default="str", nullable=False)  # bool | int | float | str
    group_name: Mapped[str] = mapped_column(String(32), default="general", nullable=False)
    description: Mapped[str] = mapped_column(String(255), default="", nullable=False)
