import sqlite3

DEFAULT_DB_PATH = "tasks.db"


def connect(db_path: str = DEFAULT_DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: str = DEFAULT_DB_PATH) -> None:
    with connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                done INTEGER NOT NULL DEFAULT 0
            )
            """
        )


def _to_task(row: sqlite3.Row) -> dict:
    return {"id": row["id"], "title": row["title"], "done": bool(row["done"])}


def create_task(title: str, db_path: str = DEFAULT_DB_PATH) -> dict:
    init_db(db_path)
    with connect(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO tasks (title, done) VALUES (?, 0)",
            (title,),
        )
        row = conn.execute(
            "SELECT id, title, done FROM tasks WHERE id = ?",
            (cur.lastrowid,),
        ).fetchone()
        return _to_task(row)


def list_tasks(db_path: str = DEFAULT_DB_PATH) -> list[dict]:
    init_db(db_path)
    with connect(db_path) as conn:
        rows = conn.execute(
            "SELECT id, title, done FROM tasks ORDER BY id"
        ).fetchall()
        return [_to_task(row) for row in rows]


def mark_done(task_id: int, db_path: str = DEFAULT_DB_PATH) -> dict | None:
    init_db(db_path)
    with connect(db_path) as conn:
        cur = conn.execute(
            "UPDATE tasks SET done = 1 WHERE id = ?",
            (task_id,),
        )
        if cur.rowcount == 0:
            return None
        row = conn.execute(
            "SELECT id, title, done FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()
        return _to_task(row)
