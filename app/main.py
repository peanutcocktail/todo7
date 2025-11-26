from itertools import count
from pathlib import Path
from typing import Dict

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel


app = FastAPI(title="Minimal TODO App")

FRONTEND_DIR = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


class TodoCreate(BaseModel):
    title: str


class TodoUpdate(BaseModel):
    title: str | None = None
    completed: bool | None = None


_id_counter = count(1)
todos: Dict[int, Dict[str, object]] = {}


def _get_todo(todo_id: int) -> Dict[str, object]:
    if todo_id not in todos:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todos[todo_id]


@app.get("/api/todos")
async def list_todos():
    return list(todos.values())


@app.post("/api/todos", status_code=201)
async def create_todo(todo: TodoCreate):
    title = todo.title.strip()
    if not title:
        raise HTTPException(status_code=400, detail="Title cannot be empty")
    todo_id = next(_id_counter)
    todos[todo_id] = {"id": todo_id, "title": title, "completed": False}
    return todos[todo_id]


@app.patch("/api/todos/{todo_id}")
async def update_todo(todo_id: int, update: TodoUpdate):
    current = _get_todo(todo_id)
    if update.title is not None:
        title = update.title.strip()
        if not title:
            raise HTTPException(status_code=400, detail="Title cannot be empty")
        current["title"] = title
    if update.completed is not None:
        current["completed"] = update.completed
    return current


@app.delete("/api/todos/{todo_id}", status_code=204)
async def delete_todo(todo_id: int):
    _get_todo(todo_id)
    del todos[todo_id]
    return None


@app.get("/")
async def index():
    return FileResponse(FRONTEND_DIR / "index.html")
