"""初始化数据库表结构并写入幂等演示种子数据。

用法（在 backend/ 目录下）：
    uv run python scripts/init_db.py
"""

from __future__ import annotations

import asyncio
from datetime import datetime
from pathlib import Path
import sys

# 支持直接 python scripts/init_db.py 运行
BACKEND_ROOT = Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker

from app.core.database import Base, build_engine
from app.core.security import hash_password
import app.models  # noqa: F401
from app.models.book import Book
from app.models.category import Category
from app.models.merchant import Merchant
from app.models.transaction import Transaction
from app.models.user import User


async def seed_initial_data(session: AsyncSession) -> None:
    """幂等写入系统基础分类、商户、管理员与演示用户数据。"""
    # 1. 管理员与演示账号
    async def ensure_user(
        account: str, nickname: str, password: str, role: str = "user"
    ) -> User:
        res = await session.execute(select(User).where(User.account == account))
        user = res.scalar_one_or_none()
        if user is None:
            user = User(
                account=account,
                nickname=nickname,
                password_hash=hash_password(password),
                role=role,
                status="active",
                monthly_ai_quota=500 if role == "admin" else 200,
            )
            session.add(user)
            await session.flush()
        return user

    await ensure_user("admin", "系统管理员", "admin1234", role="admin")
    demo_user = await ensure_user("demo", "晓雨", "demo1234", role="user")
    await ensure_user("xuehua_97", "晓雨", "demo1234", role="user")

    # 2. 二级分类体系
    cat_count_res = await session.execute(select(Category.id).limit(1))
    cat_by_name: dict[str, Category] = {}
    if cat_count_res.scalar_one_or_none() is None:
        tree = [
            ("餐饮", "expense", "food", "#F29A38", True, ["正餐", "外卖", "咖啡饮品"]),
            ("交通", "expense", "car", "#3B82F6", True, ["地铁公交", "打车"]),
            ("日用", "expense", "bag", "#0EA37B", True, ["商超百货", "数码配件"]),
            ("娱乐", "expense", "gamepad", "#8B5CF6", True, ["电影演出", "聚会"]),
            ("居住", "expense", "house", "#64748B", True, ["水电燃气", "房租物业"]),
            ("医疗", "expense", "heart", "#EF4444", True, ["门诊购药"]),
            ("学习", "expense", "study", "#0284C7", True, ["书籍课程"]),
            ("工资", "income", "wallet", "#0EA37B", False, ["月薪", "奖金"]),
        ]
        for idx, (name, direction, icon, color, budgeted, children) in enumerate(tree, start=1):
            parent = Category(
                parent_id=None,
                name=name,
                direction=direction,
                icon=icon,
                color=color,
                budgeted=budgeted,
                enabled=True,
                sort_order=idx * 10,
            )
            session.add(parent)
            await session.flush()
            cat_by_name[name] = parent
            for c_idx, child_name in enumerate(children, start=1):
                child = Category(
                    parent_id=parent.id,
                    name=child_name,
                    direction=direction,
                    icon=icon,
                    color=color,
                    budgeted=budgeted,
                    enabled=True,
                    sort_order=c_idx * 10,
                )
                session.add(child)
                await session.flush()
                cat_by_name[f"{name}/{child_name}"] = child
    else:
        all_cats = (await session.execute(select(Category))).scalars().all()
        id_map = {c.id: c for c in all_cats}
        for c in all_cats:
            if c.parent_id is None:
                cat_by_name[c.name] = c
            elif c.parent_id in id_map:
                cat_by_name[f"{id_map[c.parent_id].name}/{c.name}"] = c

    # 3. 商户库
    merchant_exists = (await session.execute(select(Merchant.id).limit(1))).scalar_one_or_none()
    merchant_map: dict[str, Merchant] = {}
    if merchant_exists is None:
        seed_merchants = [
            ("海底捞", ["海底捞火锅", "海底捞（万象城店）"], "餐饮/正餐", 12, "manual", "normal"),
            ("美团外卖", ["美团", "美团跑腿"], "餐饮/外卖", 28, "auto", "normal"),
            ("星巴克", ["Starbucks", "星巴克咖啡"], "餐饮/咖啡饮品", 15, "auto", "normal"),
            ("田老师红烧肉", ["田老师"], "餐饮/正餐", 9, "auto", "normal"),
            ("滴滴出行", ["滴滴快车", "滴滴专车"], "交通/打车", 19, "auto", "normal"),
            ("永辉超市", ["永辉生活"], "日用/商超百货", 11, "auto", "normal"),
            ("国网电力", ["国家电网"], "居住/水电燃气", 6, "manual", "normal"),
        ]
        for name, aliases, cat_key, hits, source, status in seed_merchants:
            cat = cat_by_name.get(cat_key)
            m = Merchant(
                name=name,
                aliases=aliases,
                default_category_id=cat.id if cat else None,
                hit_count=hits,
                source=source,
                status=status,
            )
            session.add(m)
            await session.flush()
            merchant_map[name] = m
    else:
        for m in (await session.execute(select(Merchant))).scalars().all():
            merchant_map[m.name] = m

    # 4. 演示用户的默认账本与示例流水
    demo_books = (
        await session.execute(select(Book).where(Book.user_id == demo_user.id))
    ).scalars().all()
    if not demo_books:
        b1 = Book(user_id=demo_user.id, name="日常账本", is_default=True, is_shared=False, sort_order=1)
        b2 = Book(user_id=demo_user.id, name="家庭共享", is_default=False, is_shared=True, sort_order=2)
        b3 = Book(user_id=demo_user.id, name="旅行基金", is_default=False, is_shared=False, sort_order=3)
        session.add_all([b1, b2, b3])
        await session.flush()

        samples = [
            (b1.id, "海底捞", "餐饮/正餐", 10950, "expense", datetime(2026, 10, 24, 12, 38), "ai", "L1", "同事聚餐 AA"),
            (b1.id, "星巴克", "餐饮/咖啡饮品", 3500, "expense", datetime(2026, 10, 24, 9, 15), "manual", "manual", "拿铁一杯"),
            (b1.id, "滴滴出行", "交通/打车", 2600, "expense", datetime(2026, 10, 23, 21, 40), "ai", "L1", "加班打车回家"),
            (b2.id, "永辉超市", "日用/商超百货", 18430, "expense", datetime(2026, 10, 22, 18, 20), "import", "L2", "周末采买日用品"),
            (b1.id, "工资代发", "工资/月薪", 820000, "income", datetime(2026, 10, 15, 10, 0), "import", "L1", "10 月工资"),
        ]
        for book_id, m_name, cat_key, amt, direction, occurred, source, cls_src, note in samples:
            cat = cat_by_name.get(cat_key)
            merch = merchant_map.get(m_name)
            session.add(
                Transaction(
                    user_id=demo_user.id,
                    book_id=book_id,
                    category_id=cat.id if cat else None,
                    merchant_id=merch.id if merch else None,
                    merchant_name=m_name,
                    amount_cent=amt,
                    direction=direction,
                    occurred_at=occurred,
                    source=source,
                    classify_source=cls_src,
                    note=note,
                    budgeted=direction == "expense",
                )
            )

    await session.commit()


async def init_database(engine: AsyncEngine | None = None) -> None:
    own_engine = engine is None
    target_engine = engine or build_engine()
    try:
        async with target_engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        session_factory = async_sessionmaker(
            bind=target_engine, class_=AsyncSession, expire_on_commit=False
        )
        async with session_factory() as session:
            await seed_initial_data(session)
    finally:
        if own_engine:
            await target_engine.dispose()


if __name__ == "__main__":
    asyncio.run(init_database())
    print("Database initialized and seeded successfully.")
