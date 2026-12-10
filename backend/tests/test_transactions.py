from httpx import AsyncClient
import pytest
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.transaction import Transaction
from tests.conftest import login_headers


@pytest.mark.asyncio
async def test_transactions_crud_summary_and_soft_delete(
    client: AsyncClient,
    demo_headers: dict[str, str],
    db_session: AsyncSession,
) -> None:
    books = (await client.get("/api/v1/books", headers=demo_headers)).json()
    default_book_id = books[0]["id"]
    cats = (await client.get("/api/v1/categories/tree", headers=demo_headers)).json()
    food_parent = next(c for c in cats if c["name"] == "餐饮")
    takeout_cat = next(c for c in food_parent["children"] if c["name"] == "外卖")

    # 查 2026-10 汇总
    before = await client.get(
        "/api/v1/transactions",
        headers=demo_headers,
        params={"month": "2026-10"},
    )
    assert before.status_code == 200
    before_body = before.json()
    assert before_body["total"] == 5
    assert before_body["summary"]["income_cent"] == 820000
    assert before_body["summary"]["expense_cent"] == 10950 + 3500 + 2600 + 18430

    # 新增一笔外卖支出
    created = await client.post(
        "/api/v1/transactions",
        headers=demo_headers,
        json={
            "book_id": default_book_id,
            "category_id": takeout_cat["id"],
            "merchant_name": "美团外卖",
            "amount_cent": 4280,
            "direction": "expense",
            "occurred_at": "2026-10-25T12:10:00",
            "note": "工作日午饭",
            "budgeted": True,
        },
    )
    assert created.status_code == 201
    tx = created.json()
    assert tx["category_path"] == "餐饮 / 外卖"
    assert tx["merchant_id"] is not None  # 自动关联到商户库「美团外卖」

    # 按大类「餐饮」筛选应能命中子分类「餐饮 / 外卖」
    by_parent = await client.get(
        "/api/v1/transactions",
        headers=demo_headers,
        params={"category_id": food_parent["id"], "month": "2026-10"},
    )
    assert by_parent.status_code == 200
    assert any(item["id"] == tx["id"] for item in by_parent.json()["items"])

    # 编辑金额
    patched = await client.patch(
        f"/api/v1/transactions/{tx['id']}",
        headers=demo_headers,
        json={"amount_cent": 4500, "note": "加了个煎蛋"},
    )
    assert patched.status_code == 200
    assert patched.json()["amount_cent"] == 4500
    assert patched.json()["note"] == "加了个煎蛋"

    # 跨用户隔离：另一个用户不能查看或删除 demo 的流水
    other_headers = await login_headers(client, "xuehua_97", "demo1234")
    cross = await client.get(f"/api/v1/transactions/{tx['id']}", headers=other_headers)
    assert cross.status_code == 404

    # 软删除：API 不可见但数据库保留 is_deleted=True
    deleted = await client.delete(f"/api/v1/transactions/{tx['id']}", headers=demo_headers)
    assert deleted.status_code == 200
    gone = await client.get(f"/api/v1/transactions/{tx['id']}", headers=demo_headers)
    assert gone.status_code == 404

    row = (
        await db_session.execute(select(Transaction).where(Transaction.id == tx["id"]))
    ).scalar_one()
    assert row.is_deleted is True
    assert row.deleted_at is not None
