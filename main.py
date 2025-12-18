from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
from uuid import uuid4



app = FastAPI()

# Разрешаем запросы с фронта
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Хранилище задач (просто список в памяти)
tasks = []


@app.get("/tasks")
def get_tasks():
    return tasks


@app.post("/tasks")
def create_task(title: str, description: str = ""):
    task = {
        "id": str(uuid4()),
        "title": title,
        "description": description,
        "completed": False,
        "created_at": datetime.now().isoformat()
    }
    tasks.append(task)
    return task


@app.patch("/tasks/{task_id}")
def toggle_task(task_id: str):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            return task

    return {"error": "Task not found"}


@app.delete("/tasks/{task_id}")
def delete_task(task_id: str):
    global tasks
    tasks = [task for task in tasks if task["id"] != task_id]
    return {"status": "deleted"}
