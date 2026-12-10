from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.schemas.common import MessageResponse
from app.schemas.transaction import (
    TransactionCreate,
    TransactionListRes,
    TransactionRes,
    TransactionUpdate,
)
from app.service import transaction_service

router = APIRouter(prefix="/transactions", tags=["交易流水"])


@router.get("", response_model=TransactionListRes)
async def list_transactions(
    book_id: int | None = None,
    category_id: int | None = None,
    direction: str | None = Query(default=None, pattern="^(expense|income|transfer)$"),
    source: str | None = Query(default=None, pattern="^(manual|ai|import)$"),
    month: str | None = Query(default=None, description="按月筛选，格式 YYYY-MM"),
    keyword: str | None = None,
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> TransactionListRes:
    return await transaction_service.list_transactions(
        db,
        user_id=current_user.id,
        book_id=book_id,
        category_id=category_id,
        direction=direction,
        source=source,
        month=month,
        keyword=keyword,
        page=page,
        page_size=page_size,
    )


@router.post("", response_model=TransactionRes, status_code=status.HTTP_201_CREATED)
async def create_transaction(
    req: TransactionCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> TransactionRes:
    return await transaction_service.create_transaction(db, user_id=current_user.id, req=req)


@router.get("/{tx_id}", response_model=TransactionRes)
async def get_transaction(
    tx_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> TransactionRes:
    return await transaction_service.get_transaction(db, user_id=current_user.id, tx_id=tx_id)


@router.patch("/{tx_id}", response_model=TransactionRes)
async def update_transaction(
    tx_id: int,
    req: TransactionUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> TransactionRes:
    return await transaction_service.update_transaction(
        db, user_id=current_user.id, tx_id=tx_id, req=req
    )


@router.delete("/{tx_id}", response_model=MessageResponse)
async def delete_transaction(
    tx_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    await transaction_service.soft_delete_transaction(db, user_id=current_user.id, tx_id=tx_id)
    return MessageResponse(message="流水已删除")
