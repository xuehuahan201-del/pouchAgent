from httpx import AsyncClient
import pytest


@pytest.mark.asyncio
async def test_books_crud(client: AsyncClient, demo_headers: dict[str, str]) -> None:
    listed = await client.get("/api/v1/books", headers=demo_headers)
    assert listed.status_code == 200
    assert len(listed.json()) == 3

    created = await client.post(
        "/api/v1/books",
        headers=demo_headers,
        json={"name": "装修账本", "is_shared": True},
    )
    assert created.status_code == 201
    new_id = created.json()["id"]

    updated = await client.patch(
        f"/api/v1/books/{new_id}",
        headers=demo_headers,
        json={"name": "新房装修", "is_default": True},
    )
    assert updated.status_code == 200
    assert updated.json()["name"] == "新房装修"
    assert updated.json()["is_default"] is True

    # 删除当前默认账本会自动转移默认标记到剩余账本
    deleted = await client.delete(f"/api/v1/books/{new_id}", headers=demo_headers)
    assert deleted.status_code == 200

    after = (await client.get("/api/v1/books", headers=demo_headers)).json()
    assert len(after) == 3
    assert any(b["is_default"] for b in after)


@pytest.mark.asyncio
async def test_categories_tree_and_admin_crud(
    client: AsyncClient, demo_headers: dict[str, str], admin_headers: dict[str, str]
) -> None:
    tree_res = await client.get("/api/v1/categories/tree", headers=demo_headers)
    assert tree_res.status_code == 200
    tree = tree_res.json()
    assert len(tree) >= 7
    assert any(node["name"] == "餐饮" and len(node["children"]) >= 2 for node in tree)

    # 普通用户禁止创建分类
    forbidden = await client.post(
        "/api/v1/categories",
        headers=demo_headers,
        json={"name": "宠物", "direction": "expense"},
    )
    assert forbidden.status_code == 403

    # 管理员创建一级分类与二级分类
    parent = await client.post(
        "/api/v1/categories",
        headers=admin_headers,
        json={"name": "宠物", "direction": "expense", "icon": "heart", "color": "#F29A38"},
    )
    assert parent.status_code == 201
    parent_id = parent.json()["id"]

    child = await client.post(
        "/api/v1/categories",
        headers=admin_headers,
        json={"parent_id": parent_id, "name": "猫粮", "direction": "expense"},
    )
    assert child.status_code == 201
    child_id = child.json()["id"]

    # 禁止创建三级分类
    level3 = await client.post(
        "/api/v1/categories",
        headers=admin_headers,
        json={"parent_id": child_id, "name": "冻干", "direction": "expense"},
    )
    assert level3.status_code == 400

    # 有子分类时禁止删除父分类
    conflict = await client.delete(f"/api/v1/categories/{parent_id}", headers=admin_headers)
    assert conflict.status_code == 409

    # 先删子分类再删父分类成功
    assert (await client.delete(f"/api/v1/categories/{child_id}", headers=admin_headers)).status_code == 200
    assert (await client.delete(f"/api/v1/categories/{parent_id}", headers=admin_headers)).status_code == 200


@pytest.mark.asyncio
async def test_merchants_crud_and_merge(
    client: AsyncClient, demo_headers: dict[str, str], admin_headers: dict[str, str]
) -> None:
    res = await client.get("/api/v1/merchants", headers=demo_headers, params={"keyword": "海底捞"})
    assert res.status_code == 200
    assert res.json()["total"] == 1
    target_id = res.json()["items"][0]["id"]

    # 管理员新增一个待归并商户
    dup_m = await client.post(
        "/api/v1/merchants",
        headers=admin_headers,
        json={
            "name": "海底捞万象城门店",
            "aliases": ["HDL万象城"],
            "source": "auto",
            "status": "pending-merge",
        },
    )
    assert dup_m.status_code == 201
    dup_id = dup_m.json()["id"]

    # 归并到主商户
    merged = await client.post(
        "/api/v1/merchants/merge",
        headers=admin_headers,
        json={"target_id": target_id, "source_ids": [dup_id]},
    )
    assert merged.status_code == 200
    aliases = merged.json()["aliases"]
    assert "海底捞万象城门店" in aliases
    assert "HDL万象城" in aliases

    # 源商户已被清理
    check = await client.get("/api/v1/merchants", headers=demo_headers, params={"keyword": "海底捞万象城门店"})
    assert check.json()["total"] == 0
