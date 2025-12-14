from pydantic import BaseModel
from typing import Optional


# Request Model
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None


# Response Model
class Task(TaskCreate):
    id: int
    completed: bool = False