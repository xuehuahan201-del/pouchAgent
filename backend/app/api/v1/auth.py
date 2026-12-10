from fastapi import APIRouter, Depends, File, UploadFile, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.schemas.auth import (
    LoginReq,
    PasswordChangeReq,
    ProfileUpdateReq,
    RegisterReq,
    TokenRes,
    UserProfileRes,
)
from app.service import auth_service

router = APIRouter(prefix="/auth", tags=["认证与用户资料"])


@router.post("/register", response_model=TokenRes, status_code=status.HTTP_201_CREATED)
async def register(req: RegisterReq, db: AsyncSession = Depends(get_db)) -> TokenRes:
    return await auth_service.register_user(db, req)


@router.post("/login", response_model=TokenRes)
async def login(req: LoginReq, db: AsyncSession = Depends(get_db)) -> TokenRes:
    return await auth_service.login_user(db, req)


@router.get("/me", response_model=UserProfileRes)
async def me(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> UserProfileRes:
    return await auth_service.to_user_profile(db, current_user)


@router.patch("/me", response_model=UserProfileRes)
async def update_me(
    req: ProfileUpdateReq,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> UserProfileRes:
    return await auth_service.update_profile(db, current_user, req)


@router.post("/password", response_model=TokenRes)
async def change_password(
    req: PasswordChangeReq,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> TokenRes:
    return await auth_service.change_password(db, current_user, req)


@router.post("/avatar", response_model=UserProfileRes)
async def upload_avatar(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> UserProfileRes:
    return await auth_service.upload_avatar(db, current_user, file)
