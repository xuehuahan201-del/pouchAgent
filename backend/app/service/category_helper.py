from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.category import Category


async def build_category_path_map(db: AsyncSession) -> dict[int, str]:
    """一次性查询所有分类并构建 {id: '大类 / 小类'} 路径映射。"""
    cats = (await db.execute(select(Category))).scalars().all()
    by_id = {c.id: c for c in cats}
    paths: dict[int, str] = {}
    for c in cats:
        if c.parent_id and c.parent_id in by_id:
            paths[c.id] = f"{by_id[c.parent_id].name} / {c.name}"
        else:
            paths[c.id] = c.name
    return paths
