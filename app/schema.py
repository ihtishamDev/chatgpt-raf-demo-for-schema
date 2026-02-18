from pydantic import BaseModel
from typing import Optional

class TaskCreate(BaseModel):
    title: str
    notes: Optional[str] = None

class TaskResponse(TaskCreate):
    id: int