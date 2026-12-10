from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import and_, func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import require_admin
from app.models.observability import AiCallLog
from app.models.transaction import Transaction
from app.models.user import User
from app.schemas.admin_user import AdminUserListRes, AdminUserRes, AdminUserUpdateReq

router = APIRouter(prefix="/admin/users", tags=["管理端 · 用户管理"])


@router.get("", response_model=AdminUserListRes)
async def list_admin_users(
    keyword: str | None = None,
    status_filter: str | None = Query(
        default=None, alias="status", pattern="^(active|quota-warning|disabled)$"
    ),
    role: str | None = Query(default=None, pattern="^(user|admin)$"),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    _: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> AdminUserListRes:
    filters = []
    if keyword and keyword.strip():
        kw = f"%{keyword.strip()}%"
        filters.append(or_(User.account.ilike(kw), User.nickname.ilike(kw)))
    if status_filter:
        filters.append(User.status == status_filter)
    if role:
        filters.append(User.role == role)

    where_clause = and_(*filters) if filters else True
    total = int((await db.execute(select(func.count(User.id)).where(where_clause))).scalar_one())
    users = (
        await db.execute(
            select(User)
            .where(where_clause)
            .order_by(User.id.asc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
    ).scalars().all()

    user_ids = [u.id for u in users]
    tx_map: dict[int, int] = {}
    ai_map: dict[int, int] = {}
    if user_ids:
        tx_rows = await db.execute(
            select(Transaction.user_id, func.count(Transaction.id))
            .where(Transaction.user_id.in_(user_ids), Transaction.is_deleted.is_(False))
            .group_by(Transaction.user_id)
        )
        tx_map = {int(uid): int(cnt) for uid, cnt in tx_rows.all()}

        ai_rows = await db.execute(
            select(AiCallLog.user_id, func.count(AiCallLog.id))
            .where(AiCallLog.user_id.in_(user_ids))
            .group_by(AiCallLog.user_id)
        )
        ai_map = {int(uid): int(cnt) for uid, cnt in ai_rows.all() if uid is not None}

    items = [
        AdminUserRes(
            id=u.id,
            account=u.account,
            nickname=u.nickname,
            role=u.role,
            status=u.status,
            monthly_ai_quota=u.monthly_ai_quota,
            tx_count=tx_map.get(u.id, 0),
            ai_call_count=ai_map.get(u.id, 0),
            created_at=u.created_at,
        )
        for u in users
    ]
    return AdminUserListRes(total=total, page=page, page_size=page_size, items=items)


@router.patch("/{user_id}", response_model=AdminUserRes)
async def update_admin_user(
    user_id: int,
    req: AdminUserUpdateReq,
    admin_user: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> AdminUserRes:
    user = (await db.execute(select(User).where(User.id == user_id))).scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="用户不存在")

    data = req.model_dump(exclude_unset=True)
    if user.id == admin_user.id and data.get("status") == "disabled":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="不能禁用当前登录的管理员账号")

    if "status" in data and data["status"] is not None:
        if data["status"] == "disabled" and user.status != "disabled":
            user.token_version += 1  # 禁用用户立即踢下线
        user.status = data["status"]
    if "monthly_ai_quota" in data and data["monthly_ai_quota"] is not None:
        user.monthly_ai_quota = data["monthly_ai_quota"]
    if "role" in data and data["role"] is not None:
        if user.id == admin_user.id and data["role"] != "admin":
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="不能撤销自己的管理员权限")
        user.role = data["role"]

    await db.commit()
    await db.refresh(user)

    tx_count = int(
        (
            await db.execute(
                select(func.count(Transaction.id)).where(
                    Transaction.user_id == user.id, Transaction.is_deleted.is_(False)
                )
            )
        ).scalar_one()
    )
    ai_count = int(
        (
            await db.execute(select(func.count(AiCallLog.id)).where(AiCallLog.user_id == user.id))
        ).scalar_one()
    )
    return AdminUserRes(
        id=user.id,
        account=user.account,
        nickname=user.nickname,
        role=user.role,
        status=user.status,
        monthly_ai_quota=user.monthly_ai_quota,
        tx_count=tx_count,
        ai_call_count=ai_count,
        created_at=user.created_at,
    )
