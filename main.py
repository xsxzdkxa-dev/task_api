from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from db import init_db, add_task, list_tasks, mark_done, delete_task

BASE_DIR = Path(__file__).resolve().parent


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


@app.get("/")
def serve_frontend():
    return FileResponse(BASE_DIR / "static" / "index.html")


class TaskCreate(BaseModel):
    title: str
    priority: str = "MEDIUM"


@app.get("/tasks")
def get_tasks():
    return list_tasks()


@app.post("/tasks", status_code=201)
def create_task(payload: TaskCreate):
    task_id = add_task(payload.title, payload.priority)
    return {"id": task_id, "status": "created"}


@app.patch("/tasks/{task_id}/done")
def complete_task(task_id: int):
    updated = mark_done(task_id)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"id": task_id, "done": True}


@app.delete("/tasks/{task_id}")
def remove_task(task_id: int):
    deleted = delete_task(task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"id": task_id, "deleted": True}
