from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class RegisterReq(BaseModel):
    account: str = Field(min_length=3, max_length=64, pattern=r"^[A-Za-z0-9_.-]+$")
    password: str = Field(min_length=6, max_length=128)
    nickname: str | None = Field(default=None, min_length=1, max_length=64)


class LoginReq(BaseModel):
    account: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=1, max_length=128)
    remember: bool = False


class UserProfileRes(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    account: str
    nickname: str
    avatar_url: str | None = None
    role: str
    status: str
    monthly_ai_quota: int
    tx_count: int = 0
    created_at: datetime


class TokenRes(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserProfileRes


class ProfileUpdateReq(BaseModel):
    nickname: str = Field(min_length=1, max_length=64)


class PasswordChangeReq(BaseModel):
    old_password: str = Field(min_length=1, max_length=128)
    new_password: str = Field(min_length=6, max_length=128)
