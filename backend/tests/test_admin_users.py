from httpx import AsyncClient
import pytest


@pytest.mark.asyncio
async def test_admin_users_management_and_instant_disable(
    client: AsyncClient,
    demo_headers: dict[str, str],
    admin_headers: dict[str, str],
) -> None:
    # 普通用户禁止访问管理端用户接口
    denied = await client.get("/api/v1/admin/users", headers=demo_headers)
    assert denied.status_code == 403

    # 管理员查询用户列表
    listed = await client.get("/api/v1/admin/users", headers=admin_headers)
    assert listed.status_code == 200
    users = listed.json()["items"]
    demo_user = next(u for u in users if u["account"] == "demo")
    admin_user = next(u for u in users if u["account"] == "admin")
    assert demo_user["tx_count"] == 5

    # 管理员禁止禁用自己
    self_disable = await client.patch(
        f"/api/v1/admin/users/{admin_user['id']}",
        headers=admin_headers,
        json={"status": "disabled"},
    )
    assert self_disable.status_code == 400

    # 调整配额并禁用 demo 用户 -> demo 现有 JWT 立即失效且无法重新登录
    disabled = await client.patch(
        f"/api/v1/admin/users/{demo_user['id']}",
        headers=admin_headers,
        json={"status": "disabled", "monthly_ai_quota": 50},
    )
    assert disabled.status_code == 200
    assert disabled.json()["status"] == "disabled"
    assert disabled.json()["monthly_ai_quota"] == 50

    kicked = await client.get("/api/v1/auth/me", headers=demo_headers)
    assert kicked.status_code == 403

    relogin = await client.post(
        "/api/v1/auth/login",
        json={"account": "demo", "password": "demo1234"},
    )
    assert relogin.status_code == 403
