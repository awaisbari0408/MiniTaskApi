from fastapi import APIRouter, HTTPException
from typing import List
from .models import Task, TaskCreate


router = APIRouter()


# In memory storage
tasks: List[Task] = []

# API Endpoints
# Create Task
@router.post("/tasks", response_model=Task)
def create_task(task: TaskCreate):
    new_task = Task(
        id=len(tasks) + 1,
        title=task.title,
        description=task.description,
        completed=False
    )
    tasks.append(new_task)
    return new_task

# Get tasks
@router.get("/tasks", response_model=List[Task])
def get_tasks():
    return tasks

# Completion marking
@router.put("/tasks/{task_id}", response_model=Task)
def complete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            task.completed = True
            return task

    raise HTTPException(status_code=404, detail="Task not found!")