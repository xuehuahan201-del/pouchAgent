from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.book import Book
from app.models.transaction import Transaction
from app.models.user import User
from app.schemas.book import BookCreate, BookRes, BookUpdate
from app.schemas.common import MessageResponse

router = APIRouter(prefix="/books", tags=["账本管理"])


@router.get("", response_model=list[BookRes])
async def list_books(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[BookRes]:
    books = (
        await db.execute(
            select(Book)
            .where(Book.user_id == current_user.id)
            .order_by(Book.is_default.desc(), Book.sort_order.asc(), Book.id.asc())
        )
    ).scalars().all()

    counts_res = await db.execute(
        select(Transaction.book_id, func.count(Transaction.id))
        .where(Transaction.user_id == current_user.id, Transaction.is_deleted.is_(False))
        .group_by(Transaction.book_id)
    )
    count_map = {int(bid): int(cnt) for bid, cnt in counts_res.all()}

    return [
        BookRes(
            id=b.id,
            name=b.name,
            is_default=b.is_default,
            is_shared=b.is_shared,
            sort_order=b.sort_order,
            tx_count=count_map.get(b.id, 0),
            created_at=b.created_at,
        )
        for b in books
    ]


@router.post("", response_model=BookRes, status_code=status.HTTP_201_CREATED)
async def create_book(
    req: BookCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> BookRes:
    existing_count = int(
        (
            await db.execute(select(func.count(Book.id)).where(Book.user_id == current_user.id))
        ).scalar_one()
    )
    book = Book(
        user_id=current_user.id,
        name=req.name.strip(),
        is_default=existing_count == 0,
        is_shared=req.is_shared,
        sort_order=existing_count + 1,
    )
    db.add(book)
    await db.commit()
    await db.refresh(book)
    return BookRes(
        id=book.id,
        name=book.name,
        is_default=book.is_default,
        is_shared=book.is_shared,
        sort_order=book.sort_order,
        tx_count=0,
        created_at=book.created_at,
    )


@router.patch("/{book_id}", response_model=BookRes)
async def update_book(
    book_id: int,
    req: BookUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> BookRes:
    book = (
        await db.execute(
            select(Book).where(Book.id == book_id, Book.user_id == current_user.id)
        )
    ).scalar_one_or_none()
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="账本不存在")

    data = req.model_dump(exclude_unset=True)
    if data.get("is_default") is True:
        await db.execute(
            update(Book).where(Book.user_id == current_user.id).values(is_default=False)
        )
        book.is_default = True
    if "name" in data and data["name"] is not None:
        book.name = data["name"].strip()
    if "is_shared" in data and data["is_shared"] is not None:
        book.is_shared = data["is_shared"]
    if "sort_order" in data and data["sort_order"] is not None:
        book.sort_order = data["sort_order"]

    await db.commit()
    await db.refresh(book)

    tx_count = int(
        (
            await db.execute(
                select(func.count(Transaction.id)).where(
                    Transaction.book_id == book.id, Transaction.is_deleted.is_(False)
                )
            )
        ).scalar_one()
    )
    return BookRes(
        id=book.id,
        name=book.name,
        is_default=book.is_default,
        is_shared=book.is_shared,
        sort_order=book.sort_order,
        tx_count=tx_count,
        created_at=book.created_at,
    )


@router.delete("/{book_id}", response_model=MessageResponse)
async def delete_book(
    book_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    books = (
        await db.execute(
            select(Book).where(Book.user_id == current_user.id).order_by(Book.id.asc())
        )
    ).scalars().all()
    target = next((b for b in books if b.id == book_id), None)
    if target is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="账本不存在")
    if len(books) <= 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="至少需保留一个账本，无法删除最后一个账本",
        )

    was_default = target.is_default
    await db.delete(target)
    await db.flush()
    if was_default:
        replacement = next(b for b in books if b.id != book_id)
        replacement.is_default = True
    await db.commit()
    return MessageResponse(message="账本已删除")
