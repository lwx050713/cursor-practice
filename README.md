# 待办服务

## 1 项目用途

用 FastAPI 和标准库 `sqlite3` 提供一个最小待办接口：新增任务、列出全部任务、把指定任务标记为完成。数据默认写在当前工作目录的 `tasks.db`。

## 2 目录结构

```
.gitignore          忽略 tasks.db、__pycache__/、.pytest_cache/、.venv/
requirements.txt    直接依赖：fastapi、uvicorn、pytest、httpx
app/main.py         路由
app/db.py           建表，以及新增、列表、标记完成
app/schemas.py      请求体和返回体模型
tests/test_main.py  pytest 用例
```

没有 `app/__init__.py`。`tasks.db` 在首次调用任意接口时由 `init_db` 创建（`CREATE TABLE IF NOT EXISTS`），不在仓库源文件里。

## 3 接口列表

返回体模型 `Task` 的字段：`id`（int）、`title`（str）、`done`（bool）。数据库里 `done` 存的是整数，`0` 转成 `false`，`1` 转成 `true`。列表按 `id` 升序。

代码里没有写自定义成功状态码。下面的 `200` 是测试里断言的状态码。

### POST /tasks

新增一条任务。插入时 `done` 固定为 `0`。

- 请求体：`{"title": "<字符串>"}`。`title` 在 `TaskCreate` 里是必填 `str`，没有默认值，也没有长度限制。
- 成功返回：`200`，一个 `Task`。新建任务的 `done` 为 `false`。
- 请求体缺少 `title`，或 `title` 类型不是字符串：`422`。这是 FastAPI 对 Pydantic 校验失败的统一响应。

### GET /tasks

列出全部任务。

- 请求体：无。路径和函数参数里也没有查询参数。
- 成功返回：`200`，`Task` 数组。没有任务时返回空数组（表存在但无行时查询结果为空）。

### POST /tasks/{id}/done

把路径参数 `id`（int）对应的任务标记为完成。没有请求体。

- 成功返回：`200`，更新后的 `Task`，`done` 为 `true`。
- `id` 在表里不存在：`404`，`detail` 为 `"Task not found"`。
- `id` 不是整数：`422`。同样是 FastAPI 对 Pydantic 校验失败的统一响应。

## 4 本地运行步骤

`app/db.py` 使用了 `dict | None`，需要 Python 3.10 或更高版本。下面按 Windows 上的当前仓库来写。uvicorn 不传参时默认 `127.0.0.1:8000`。

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m uvicorn app.main:app --reload
```

在仓库根目录执行，这样才能导入 `app`。

## 5 跑测试的命令

在仓库根目录执行：

```powershell
.\.venv\Scripts\python -m pytest
```

测试通过 `httpx.ASGITransport` 调用应用，并把 `app.main.db_path` 指到每个用例自己的临时数据库，不写仓库里的 `tasks.db`。
