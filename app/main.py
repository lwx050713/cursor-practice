from fastapi import FastAPI, HTTPException

from app.db import DEFAULT_DB_PATH, create_task, list_tasks, mark_done
from app.schemas import Task, TaskCreate

app = FastAPI()
db_path = DEFAULT_DB_PATH


@app.post("/tasks", response_model=Task)
def add_task(body: TaskCreate) -> dict:
    return create_task(body.title, db_path)


@app.get("/tasks", response_model=list[Task])
def get_tasks() -> list[dict]:
    return list_tasks(db_path)


@app.post("/tasks/{id}/done", response_model=Task)
def finish_task(id: int) -> dict:
    task = mark_done(id, db_path)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task
