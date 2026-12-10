from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import get_current_user, require_admin
from app.models.category import Category
from app.models.user import User
from app.schemas.category import CategoryCreate, CategoryRes, CategoryTreeNode, CategoryUpdate
from app.schemas.common import MessageResponse

router = APIRouter(prefix="/categories", tags=["分类体系"])


@router.get("", response_model=list[CategoryRes])
async def list_categories(
    direction: str | None = Query(default=None, pattern="^(expense|income)$"),
    enabled_only: bool = Query(default=False),
    _: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[CategoryRes]:
    stmt = select(Category)
    if direction:
        stmt = stmt.where(Category.direction == direction)
    if enabled_only:
        stmt = stmt.where(Category.enabled.is_(True))
    stmt = stmt.order_by(Category.parent_id.asc().nullsfirst(), Category.sort_order.asc(), Category.id.asc())
    rows = (await db.execute(stmt)).scalars().all()
    return [CategoryRes.model_validate(c) for c in rows]


@router.get("/tree", response_model=list[CategoryTreeNode])
async def get_category_tree(
    direction: str | None = Query(default=None, pattern="^(expense|income)$"),
    enabled_only: bool = Query(default=False),
    _: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[CategoryTreeNode]:
    flat = await list_categories(direction=direction, enabled_only=enabled_only, _=_, db=db)
    roots: dict[int, CategoryTreeNode] = {}
    ordered_roots: list[CategoryTreeNode] = []
    for item in flat:
        if item.parent_id is None:
            node = CategoryTreeNode(**item.model_dump(), children=[])
            roots[item.id] = node
            ordered_roots.append(node)
    for item in flat:
        if item.parent_id is not None and item.parent_id in roots:
            roots[item.parent_id].children.append(item)
    return ordered_roots


@router.post("", response_model=CategoryRes, status_code=status.HTTP_201_CREATED)
async def create_category(
    req: CategoryCreate,
    _: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> CategoryRes:
    if req.parent_id is not None:
        parent = (
            await db.execute(select(Category).where(Category.id == req.parent_id))
        ).scalar_one_or_none()
        if parent is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="父分类不存在")
        if parent.parent_id is not None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="分类体系最多支持二级"
            )

    cat = Category(
        parent_id=req.parent_id,
        name=req.name.strip(),
        direction=req.direction,
        icon=req.icon,
        color=req.color,
        budgeted=req.budgeted,
        enabled=req.enabled,
        sort_order=req.sort_order,
    )
    db.add(cat)
    await db.commit()
    await db.refresh(cat)
    return CategoryRes.model_validate(cat)


@router.patch("/{category_id}", response_model=CategoryRes)
async def update_category(
    category_id: int,
    req: CategoryUpdate,
    _: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> CategoryRes:
    cat = (
        await db.execute(select(Category).where(Category.id == category_id))
    ).scalar_one_or_none()
    if cat is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="分类不存在")

    for field, val in req.model_dump(exclude_unset=True).items():
        if val is not None:
            setattr(cat, field, val.strip() if isinstance(val, str) else val)

    await db.commit()
    await db.refresh(cat)
    return CategoryRes.model_validate(cat)


@router.delete("/{category_id}", response_model=MessageResponse)
async def delete_category(
    category_id: int,
    _: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    cat = (
        await db.execute(select(Category).where(Category.id == category_id))
    ).scalar_one_or_none()
    if cat is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="分类不存在")

    child_cnt = int(
        (
            await db.execute(select(func.count(Category.id)).where(Category.parent_id == category_id))
        ).scalar_one()
    )
    if child_cnt > 0:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="该分类下仍存在子分类，请先删除子分类",
        )

    await db.delete(cat)
    await db.commit()
    return MessageResponse(message="分类已删除")
