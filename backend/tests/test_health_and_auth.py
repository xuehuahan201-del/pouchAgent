from httpx import AsyncClient
import pytest


@pytest.mark.asyncio
async def test_health_and_openapi(client: AsyncClient) -> None:
    health = await client.get("/health")
    assert health.status_code == 200
    assert health.json()["status"] == "ok"

    schema = await client.get("/openapi.json")
    assert schema.status_code == 200
    paths = schema.json()["paths"]
    for expected in [
        "/api/v1/auth/login",
        "/api/v1/auth/register",
        "/api/v1/books",
        "/api/v1/categories/tree",
        "/api/v1/merchants/merge",
        "/api/v1/transactions",
        "/api/v1/admin/users",
    ]:
        assert expected in paths


@pytest.mark.asyncio
async def test_register_login_profile_and_password_revocation(client: AsyncClient) -> None:
    # 未登录访问受保护接口返回 401
    unauth = await client.get("/api/v1/auth/me")
    assert unauth.status_code == 401

    # 注册新用户，自动建默认账本
    reg = await client.post(
        "/api/v1/auth/register",
        json={"account": "alice_01", "password": "password123", "nickname": "爱丽丝"},
    )
    assert reg.status_code == 201
    reg_body = reg.json()
    assert reg_body["user"]["account"] == "alice_01"
    assert reg_body["user"]["role"] == "user"
    old_headers = {"Authorization": f"Bearer {reg_body['access_token']}"}

    # 重复注册返回 409
    dup = await client.post(
        "/api/v1/auth/register",
        json={"account": "alice_01", "password": "password123"},
    )
    assert dup.status_code == 409

    # 自动创建了默认账本
    books = await client.get("/api/v1/books", headers=old_headers)
    assert books.status_code == 200
    assert len(books.json()) == 1
    assert books.json()[0]["is_default"] is True

    # 修改昵称
    patched = await client.patch(
        "/api/v1/auth/me", headers=old_headers, json={"nickname": "小爱"}
    )
    assert patched.status_code == 200
    assert patched.json()["nickname"] == "小爱"

    # 修改密码后旧 token 立即失效，新 token 正常可用
    pwd_res = await client.post(
        "/api/v1/auth/password",
        headers=old_headers,
        json={"old_password": "password123", "new_password": "newpass456"},
    )
    assert pwd_res.status_code == 200
    new_headers = {"Authorization": f"Bearer {pwd_res.json()['access_token']}"}

    stale = await client.get("/api/v1/auth/me", headers=old_headers)
    assert stale.status_code == 401

    fresh = await client.get("/api/v1/auth/me", headers=new_headers)
    assert fresh.status_code == 200
    assert fresh.json()["nickname"] == "小爱"

    # 登录校验错误密码
    bad_login = await client.post(
        "/api/v1/auth/login",
        json={"account": "alice_01", "password": "password123"},
    )
    assert bad_login.status_code == 401

    # 记住我 7 天返回更长有效期
    rem_login = await client.post(
        "/api/v1/auth/login",
        json={"account": "alice_01", "password": "newpass456", "remember": True},
    )
    assert rem_login.status_code == 200
    assert rem_login.json()["expires_in"] == 7 * 24 * 3600


@pytest.mark.asyncio
async def test_avatar_upload(client: AsyncClient, demo_headers: dict[str, str]) -> None:
    bad = await client.post(
        "/api/v1/auth/avatar",
        headers=demo_headers,
        files={"file": ("malware.exe", b"MZ1234", "application/octet-stream")},
    )
    assert bad.status_code == 400

    ok = await client.post(
        "/api/v1/auth/avatar",
        headers=demo_headers,
        files={"file": ("avatar.png", b"\x89PNG\r\n\x1a\n123456", "image/png")},
    )
    assert ok.status_code == 200
    assert ok.json()["avatar_url"].startswith("/uploads/avatars/")
