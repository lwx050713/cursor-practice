import asyncio

import httpx

from app.main import app


def _run(tmp_path, monkeypatch, scenario):
    monkeypatch.setattr("app.main.db_path", str(tmp_path / "tasks.db"))

    async def _call():
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(
            transport=transport, base_url="http://test"
        ) as client:
            await scenario(client)

    asyncio.run(_call())


def test_create_task_shows_up_in_list(tmp_path, monkeypatch):
    async def scenario(client: httpx.AsyncClient):
        created = await client.post("/tasks", json={"title": "buy milk"})
        assert created.status_code == 200
        body = created.json()
        assert body["title"] == "buy milk"
        assert body["done"] is False

        listed = await client.get("/tasks")
        assert listed.status_code == 200
        assert listed.json() == [body]

    _run(tmp_path, monkeypatch, scenario)


def test_mark_task_done(tmp_path, monkeypatch):
    async def scenario(client: httpx.AsyncClient):
        created = await client.post("/tasks", json={"title": "write tests"})
        task_id = created.json()["id"]
        done = await client.post(f"/tasks/{task_id}/done")
        assert done.status_code == 200
        assert done.json()["done"] is True

        listed = await client.get("/tasks")
        assert listed.json()[0]["done"] is True

    _run(tmp_path, monkeypatch, scenario)


def test_mark_missing_task_returns_404(tmp_path, monkeypatch):
    async def scenario(client: httpx.AsyncClient):
        missing = await client.post("/tasks/999/done")
        assert missing.status_code == 404

    _run(tmp_path, monkeypatch, scenario)
