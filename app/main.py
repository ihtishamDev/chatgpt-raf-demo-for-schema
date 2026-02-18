from fastapi import FastAPI, HTTPException
from app.schema import TaskCreate, TaskResponse

app = FastAPI(title="FastAPI Add/Delete Demo")

# In-memory DB (demo)
TASKS = []
NEXT_ID = 1

@app.post("/add", response_model=TaskResponse)
def add_task(task: TaskCreate):
    global NEXT_ID
    new_task = {"id": NEXT_ID, "title": task.title, "notes": task.notes}
    TASKS.append(new_task)
    NEXT_ID += 1
    return new_task

@app.delete("/delete/{task_id}")
def delete_task(task_id: int):
    global TASKS
    for i, t in enumerate(TASKS):
        if t["id"] == task_id:
            TASKS.pop(i)
            return {"message": "Deleted successfully", "deleted_id": task_id}
    raise HTTPException(status_code=404, detail="Task not found")