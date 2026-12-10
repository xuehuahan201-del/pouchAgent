from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import and_, func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import get_current_user, require_admin
from app.models.category import Category
from app.models.merchant import Merchant
from app.models.transaction import Transaction
from app.models.user import User
from app.schemas.common import MessageResponse
from app.schemas.merchant import (
    MerchantCreate,
    MerchantListRes,
    MerchantMergeReq,
    MerchantRes,
    MerchantUpdate,
)
from app.service.category_helper import build_category_path_map

router = APIRouter(prefix="/merchants", tags=["商户库"])


def _to_res(m: Merchant, cat_paths: dict[int, str]) -> MerchantRes:
    return MerchantRes(
        id=m.id,
        name=m.name,
        aliases=list(m.aliases or []),
        default_category_id=m.default_category_id,
        default_category_path=(
            cat_paths.get(m.default_category_id) if m.default_category_id else None
        ),
        hit_count=m.hit_count,
        source=m.source,
        status=m.status,
    )


@router.get("", response_model=MerchantListRes)
async def list_merchants(
    keyword: str | None = None,
    default_category_id: int | None = None,
    source: str | None = Query(default=None, pattern="^(auto|manual)$"),
    status_filter: str | None = Query(default=None, alias="status", pattern="^(normal|pending-merge)$"),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    _: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> MerchantListRes:
    filters = []
    if keyword and keyword.strip():
        filters.append(Merchant.name.ilike(f"%{keyword.strip()}%"))
    if default_category_id is not None:
        child_ids = (
            await db.execute(select(Category.id).where(Category.parent_id == default_category_id))
        ).scalars().all()
        filters.append(Merchant.default_category_id.in_([default_category_id, *child_ids]))
    if source:
        filters.append(Merchant.source == source)
    if status_filter:
        filters.append(Merchant.status == status_filter)

    where_clause = and_(*filters) if filters else True
    total = int((await db.execute(select(func.count(Merchant.id)).where(where_clause))).scalar_one())
    rows = (
        await db.execute(
            select(Merchant)
            .where(where_clause)
            .order_by(Merchant.hit_count.desc(), Merchant.id.asc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
    ).scalars().all()
    cat_paths = await build_category_path_map(db)

    return MerchantListRes(
        total=total,
        page=page,
        page_size=page_size,
        items=[_to_res(m, cat_paths) for m in rows],
    )


@router.post("", response_model=MerchantRes, status_code=status.HTTP_201_CREATED)
async def create_merchant(
    req: MerchantCreate,
    _: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> MerchantRes:
    name = req.name.strip()
    dup = (await db.execute(select(Merchant).where(Merchant.name == name))).scalar_one_or_none()
    if dup is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="商户名称已存在")

    if req.default_category_id is not None:
        cat = (
            await db.execute(select(Category).where(Category.id == req.default_category_id))
        ).scalar_one_or_none()
        if cat is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="默认分类不存在")

    m = Merchant(
        name=name,
        aliases=[a.strip() for a in req.aliases if a.strip()],
        default_category_id=req.default_category_id,
        source=req.source,
        status=req.status,
    )
    db.add(m)
    await db.commit()
    await db.refresh(m)
    cat_paths = await build_category_path_map(db)
    return _to_res(m, cat_paths)


@router.patch("/{merchant_id}", response_model=MerchantRes)
async def update_merchant(
    merchant_id: int,
    req: MerchantUpdate,
    _: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> MerchantRes:
    m = (await db.execute(select(Merchant).where(Merchant.id == merchant_id))).scalar_one_or_none()
    if m is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="商户不存在")

    data = req.model_dump(exclude_unset=True)
    if "name" in data and data["name"] is not None:
        new_name = data["name"].strip()
        if new_name != m.name:
            dup = (
                await db.execute(select(Merchant).where(Merchant.name == new_name))
            ).scalar_one_or_none()
            if dup is not None:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="商户名称已存在")
            m.name = new_name
    if "aliases" in data and data["aliases"] is not None:
        m.aliases = [a.strip() for a in data["aliases"] if a.strip()]
    if "default_category_id" in data:
        if data["default_category_id"] is not None:
            cat = (
                await db.execute(select(Category).where(Category.id == data["default_category_id"]))
            ).scalar_one_or_none()
            if cat is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="默认分类不存在")
        m.default_category_id = data["default_category_id"]
    if "status" in data and data["status"] is not None:
        m.status = data["status"]

    await db.commit()
    await db.refresh(m)
    cat_paths = await build_category_path_map(db)
    return _to_res(m, cat_paths)


@router.post("/merge", response_model=MerchantRes)
async def merge_merchants(
    req: MerchantMergeReq,
    _: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> MerchantRes:
    source_ids = [sid for sid in set(req.source_ids) if sid != req.target_id]
    if not source_ids:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="请选择不同于目标商户的待归并项")

    target = (
        await db.execute(select(Merchant).where(Merchant.id == req.target_id))
    ).scalar_one_or_none()
    if target is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="目标主商户不存在")

    sources = (
        await db.execute(select(Merchant).where(Merchant.id.in_(source_ids)))
    ).scalars().all()
    if not sources:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="待归并商户不存在")

    merged_aliases = list(dict.fromkeys([*(target.aliases or [])]))
    for src in sources:
        target.hit_count += src.hit_count
        for candidate in [src.name, *(src.aliases or [])]:
            if candidate and candidate != target.name and candidate not in merged_aliases:
                merged_aliases.append(candidate)

    target.aliases = merged_aliases
    target.status = "normal"

    await db.execute(
        update(Transaction)
        .where(Transaction.merchant_id.in_([s.id for s in sources]))
        .values(merchant_id=target.id, merchant_name=target.name)
    )
    for src in sources:
        await db.delete(src)

    await db.commit()
    await db.refresh(target)
    cat_paths = await build_category_path_map(db)
    return _to_res(target, cat_paths)


@router.delete("/{merchant_id}", response_model=MessageResponse)
async def delete_merchant(
    merchant_id: int,
    _: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    m = (await db.execute(select(Merchant).where(Merchant.id == merchant_id))).scalar_one_or_none()
    if m is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="商户不存在")
    await db.delete(m)
    await db.commit()
    return MessageResponse(message="商户已删除")
