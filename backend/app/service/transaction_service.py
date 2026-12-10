from datetime import datetime

from fastapi import HTTPException, status
from sqlalchemy import Select, and_, case, func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.base import utcnow_naive
from app.models.book import Book
from app.models.category import Category
from app.models.merchant import Merchant
from app.models.transaction import Transaction
from app.schemas.transaction import (
    TransactionCreate,
    TransactionListRes,
    TransactionRes,
    TransactionSummaryRes,
    TransactionUpdate,
)
from app.service.category_helper import build_category_path_map


def _normalize_dt(dt: datetime) -> datetime:
    if dt.tzinfo is not None:
        return dt.replace(tzinfo=None)
    return dt


async def _resolve_merchant(db: AsyncSession, merchant_name: str) -> Merchant | None:
    cleaned = merchant_name.strip()
    if not cleaned:
        return None
    res = await db.execute(select(Merchant).where(Merchant.name == cleaned))
    merchant = res.scalar_one_or_none()
    if merchant is not None:
        merchant.hit_count += 1
    return merchant


def _to_tx_res(tx: Transaction, cat_paths: dict[int, str]) -> TransactionRes:
    return TransactionRes(
        id=tx.id,
        book_id=tx.book_id,
        category_id=tx.category_id,
        category_path=cat_paths.get(tx.category_id, "未分类") if tx.category_id else "未分类",
        merchant_id=tx.merchant_id,
        merchant_name=tx.merchant_name,
        amount_cent=tx.amount_cent,
        direction=tx.direction,
        occurred_at=tx.occurred_at,
        source=tx.source,
        classify_source=tx.classify_source,
        note=tx.note,
        budgeted=tx.budgeted,
        created_at=tx.created_at,
    )


async def list_transactions(
    db: AsyncSession,
    *,
    user_id: int,
    book_id: int | None = None,
    category_id: int | None = None,
    direction: str | None = None,
    source: str | None = None,
    month: str | None = None,
    keyword: str | None = None,
    page: int = 1,
    page_size: int = 20,
) -> TransactionListRes:
    filters = [Transaction.user_id == user_id, Transaction.is_deleted.is_(False)]
    if book_id is not None:
        filters.append(Transaction.book_id == book_id)
    if category_id is not None:
        # 传大类 ID 时，同时匹配该大类及其所有子分类
        child_ids = (
            await db.execute(select(Category.id).where(Category.parent_id == category_id))
        ).scalars().all()
        filters.append(Transaction.category_id.in_([category_id, *child_ids]))
    if direction:
        filters.append(Transaction.direction == direction)
    if source:
        filters.append(Transaction.source == source)
    if month:
        try:
            year, mon = map(int, month.split("-"))
            start = datetime(year, mon, 1)
            end = datetime(year + 1, 1, 1) if mon == 12 else datetime(year, mon + 1, 1)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="month 参数格式须为 YYYY-MM",
            )
        filters.append(Transaction.occurred_at >= start)
        filters.append(Transaction.occurred_at < end)
    if keyword and keyword.strip():
        kw = f"%{keyword.strip()}%"
        filters.append(or_(Transaction.merchant_name.ilike(kw), Transaction.note.ilike(kw)))

    where_clause = and_(*filters)

    # 聚合当期收支汇总（SQLAlchemy 2.0 聚合查询优势！）
    agg_stmt = select(
        func.count(Transaction.id),
        func.coalesce(
            func.sum(case((Transaction.direction == "income", Transaction.amount_cent), else_=0)),
            0,
        ),
        func.coalesce(
            func.sum(case((Transaction.direction == "expense", Transaction.amount_cent), else_=0)),
            0,
        ),
        func.count(func.distinct(func.date(Transaction.occurred_at))),
    ).where(where_clause)
    total, income_cent, expense_cent, active_days = (await db.execute(agg_stmt)).one()
    total_i = int(total or 0)
    income_i = int(income_cent or 0)
    expense_i = int(expense_cent or 0)
    days_i = int(active_days or 0)

    list_stmt: Select = (
        select(Transaction)
        .where(where_clause)
        .order_by(Transaction.occurred_at.desc(), Transaction.id.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
    )
    rows = (await db.execute(list_stmt)).scalars().all()
    cat_paths = await build_category_path_map(db)

    return TransactionListRes(
        total=total_i,
        page=page,
        page_size=page_size,
        summary=TransactionSummaryRes(
            income_cent=income_i,
            expense_cent=expense_i,
            balance_cent=income_i - expense_i,
            tx_count=total_i,
            daily_avg_cent=round(expense_i / days_i) if days_i > 0 else 0,
        ),
        items=[_to_tx_res(tx, cat_paths) for tx in rows],
    )


async def create_transaction(
    db: AsyncSession, *, user_id: int, req: TransactionCreate
) -> TransactionRes:
    book = (
        await db.execute(
            select(Book).where(Book.id == req.book_id, Book.user_id == user_id)
        )
    ).scalar_one_or_none()
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="账本不存在")

    if req.category_id is not None:
        cat = (
            await db.execute(select(Category).where(Category.id == req.category_id))
        ).scalar_one_or_none()
        if cat is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="分类不存在")

    merchant = await _resolve_merchant(db, req.merchant_name)
    tx = Transaction(
        user_id=user_id,
        book_id=req.book_id,
        category_id=req.category_id,
        merchant_id=merchant.id if merchant else None,
        merchant_name=req.merchant_name.strip(),
        amount_cent=req.amount_cent,
        direction=req.direction,
        occurred_at=_normalize_dt(req.occurred_at),
        source=req.source,
        classify_source=req.classify_source,
        note=req.note.strip() if req.note else None,
        budgeted=req.budgeted,
    )
    db.add(tx)
    await db.commit()
    await db.refresh(tx)
    cat_paths = await build_category_path_map(db)
    return _to_tx_res(tx, cat_paths)


async def get_transaction(db: AsyncSession, *, user_id: int, tx_id: int) -> TransactionRes:
    tx = (
        await db.execute(
            select(Transaction).where(
                Transaction.id == tx_id,
                Transaction.user_id == user_id,
                Transaction.is_deleted.is_(False),
            )
        )
    ).scalar_one_or_none()
    if tx is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="流水不存在")
    cat_paths = await build_category_path_map(db)
    return _to_tx_res(tx, cat_paths)


async def update_transaction(
    db: AsyncSession, *, user_id: int, tx_id: int, req: TransactionUpdate
) -> TransactionRes:
    tx = (
        await db.execute(
            select(Transaction).where(
                Transaction.id == tx_id,
                Transaction.user_id == user_id,
                Transaction.is_deleted.is_(False),
            )
        )
    ).scalar_one_or_none()
    if tx is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="流水不存在")

    data = req.model_dump(exclude_unset=True)
    if "book_id" in data and data["book_id"] is not None:
        book = (
            await db.execute(
                select(Book).where(Book.id == data["book_id"], Book.user_id == user_id)
            )
        ).scalar_one_or_none()
        if book is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="目标账本不存在")
        tx.book_id = data["book_id"]

    if "category_id" in data:
        if data["category_id"] is not None:
            cat = (
                await db.execute(select(Category).where(Category.id == data["category_id"]))
            ).scalar_one_or_none()
            if cat is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="分类不存在")
        tx.category_id = data["category_id"]

    if "merchant_name" in data and data["merchant_name"] is not None:
        tx.merchant_name = data["merchant_name"].strip()
        merchant = await _resolve_merchant(db, tx.merchant_name)
        tx.merchant_id = merchant.id if merchant else None

    if "amount_cent" in data and data["amount_cent"] is not None:
        tx.amount_cent = data["amount_cent"]
    if "direction" in data and data["direction"] is not None:
        tx.direction = data["direction"]
    if "occurred_at" in data and data["occurred_at"] is not None:
        tx.occurred_at = _normalize_dt(data["occurred_at"])
    if "note" in data:
        tx.note = data["note"].strip() if data["note"] else None
    if "budgeted" in data and data["budgeted"] is not None:
        tx.budgeted = data["budgeted"]

    await db.commit()
    await db.refresh(tx)
    cat_paths = await build_category_path_map(db)
    return _to_tx_res(tx, cat_paths)


async def soft_delete_transaction(db: AsyncSession, *, user_id: int, tx_id: int) -> None:
    tx = (
        await db.execute(
            select(Transaction).where(
                Transaction.id == tx_id,
                Transaction.user_id == user_id,
                Transaction.is_deleted.is_(False),
            )
        )
    ).scalar_one_or_none()
    if tx is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="流水不存在")
    tx.is_deleted = True
    tx.deleted_at = utcnow_naive()
    await db.commit()
