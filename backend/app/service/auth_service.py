from pathlib import Path
from uuid import uuid4

from fastapi import HTTPException, UploadFile, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import get_settings
from app.core.security import create_access_token, hash_password, verify_password
from app.models.book import Book
from app.models.transaction import Transaction
from app.models.user import User
from app.schemas.auth import (
    LoginReq,
    PasswordChangeReq,
    ProfileUpdateReq,
    RegisterReq,
    TokenRes,
    UserProfileRes,
)

ALLOWED_AVATAR_EXTS = {".png", ".jpg", ".jpeg", ".webp"}
MAX_AVATAR_BYTES = 2 * 1024 * 1024  # 2 MB


async def get_user_tx_count(db: AsyncSession, user_id: int) -> int:
    stmt = select(func.count(Transaction.id)).where(
        Transaction.user_id == user_id, Transaction.is_deleted.is_(False)
    )
    return int((await db.execute(stmt)).scalar_one())


async def to_user_profile(db: AsyncSession, user: User) -> UserProfileRes:
    tx_count = await get_user_tx_count(db, user.id)
    return UserProfileRes(
        id=user.id,
        account=user.account,
        nickname=user.nickname,
        avatar_url=user.avatar_url,
        role=user.role,
        status=user.status,
        monthly_ai_quota=user.monthly_ai_quota,
        tx_count=tx_count,
        created_at=user.created_at,
    )


async def register_user(db: AsyncSession, req: RegisterReq) -> TokenRes:
    account = req.account.strip()
    exists = (
        await db.execute(select(User).where(User.account == account))
    ).scalar_one_or_none()
    if exists is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="该账号已被注册",
        )

    user = User(
        account=account,
        nickname=(req.nickname or account).strip(),
        password_hash=hash_password(req.password),
        role="user",
        status="active",
    )
    db.add(user)
    await db.flush()

    # 注册即赠送默认「日常账本」
    db.add(Book(user_id=user.id, name="日常账本", is_default=True, is_shared=False, sort_order=1))
    await db.commit()
    await db.refresh(user)

    token, expires_in = create_access_token(
        user_id=user.id, role=user.role, token_version=user.token_version
    )
    return TokenRes(
        access_token=token,
        expires_in=expires_in,
        user=await to_user_profile(db, user),
    )


async def login_user(db: AsyncSession, req: LoginReq) -> TokenRes:
    account = req.account.strip()
    user = (
        await db.execute(select(User).where(User.account == account))
    ).scalar_one_or_none()
    if user is None or not verify_password(req.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="账号或密码错误",
        )
    if user.status == "disabled":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="账号已被禁用，请联系管理员",
        )

    token, expires_in = create_access_token(
        user_id=user.id,
        role=user.role,
        token_version=user.token_version,
        remember=req.remember,
    )
    return TokenRes(
        access_token=token,
        expires_in=expires_in,
        user=await to_user_profile(db, user),
    )


async def update_profile(db: AsyncSession, user: User, req: ProfileUpdateReq) -> UserProfileRes:
    user.nickname = req.nickname.strip()
    await db.commit()
    await db.refresh(user)
    return await to_user_profile(db, user)


async def change_password(db: AsyncSession, user: User, req: PasswordChangeReq) -> TokenRes:
    if not verify_password(req.old_password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="原密码不正确",
        )
    user.password_hash = hash_password(req.new_password)
    user.token_version += 1  # 使所有旧签发的 JWT 立即失效
    await db.commit()
    await db.refresh(user)

    token, expires_in = create_access_token(
        user_id=user.id, role=user.role, token_version=user.token_version
    )
    return TokenRes(
        access_token=token,
        expires_in=expires_in,
        user=await to_user_profile(db, user),
    )


async def upload_avatar(db: AsyncSession, user: User, file: UploadFile) -> UserProfileRes:
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED_AVATAR_EXTS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="仅支持 PNG / JPG / WEBP 格式头像",
        )
    content = await file.read()
    if not content or len(content) > MAX_AVATAR_BYTES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="头像文件不能为空且大小不得超过 2MB",
        )

    avatar_dir = get_settings().upload_path / "avatars"
    avatar_dir.mkdir(parents=True, exist_ok=True)
    filename = f"u{user.id}_{uuid4().hex[:12]}{suffix}"
    (avatar_dir / filename).write_bytes(content)

    user.avatar_url = f"/uploads/avatars/{filename}"
    await db.commit()
    await db.refresh(user)
    return await to_user_profile(db, user)
