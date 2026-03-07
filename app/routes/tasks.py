from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..models import Task
from ..schemas import TaskCreate
from ..dependencies import get_db, get_current_user
from typing import Optional
from fastapi import Query


router = APIRouter()


@router.post("/tasks")
def create_task(task: TaskCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):

    new_task = Task(
        title=task.title,
        user_id=user.id
    )

    db.add(new_task)
    db.commit()

    return {"message": "Task created"}


@router.get("/tasks")
def get_tasks(
    completed: Optional[bool] = Query(None),
    page: int = 1,
    limit: int = 5,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    query = db.query(Task).filter(Task.user_id == user.id)

    # filtering
    if completed is not None:
        query = query.filter(Task.completed == completed)

    # pagination
    offset = (page - 1) * limit

    tasks = query.offset(offset).limit(limit).all()

    return tasks

@router.get("/tasks/{task_id}")
def get_task(task_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):

    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user.id
    ).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task

@router.put("/tasks/{task_id}/complete")
def complete_task(task_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):

    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user.id
    ).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    task.completed = True
    db.commit()

    return {"message": "Task marked as completed"}


@router.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):

    task = db.query(Task).filter(Task.id == task_id, Task.user_id == user.id).first()

    db.delete(task)
    db.commit()

    return {"message": "Task deleted"}