from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from uuid import uuid4

app = FastAPI(title="TaskFlow API", version="1.0.0")


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    description: str = Field(default="", max_length=500)


class Task(BaseModel):
    id: str
    title: str
    description: str
    completed: bool = False


tasks: dict[str, Task] = {}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/tasks", response_model=list[Task])
def list_tasks():
    return list(tasks.values())


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: str):
    task = tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(payload: TaskCreate):
    task = Task(
        id=str(uuid4()),
        title=payload.title.strip(),
        description=payload.description.strip(),
    )
    if not task.title:
        raise HTTPException(status_code=422, detail="Title cannot be blank")
    tasks[task.id] = task
    return task


@app.patch("/tasks/{task_id}/complete", response_model=Task)
def complete_task(task_id: str):
    task = tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    updated = task.model_copy(update={"completed": True})
    tasks[task_id] = updated
    return updated
