from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..models import Task
from ..schemas import TaskCreate
from ..dependencies import get_db, get_current_user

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
def get_tasks(db: Session = Depends(get_db), user=Depends(get_current_user)):

    return db.query(Task).filter(Task.user_id == user.id).all()


@router.put("/tasks/{task_id}")
def mark_complete(task_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):

    task = db.query(Task).filter(Task.id == task_id, Task.user_id == user.id).first()

    task.completed = True
    db.commit()

    return {"message": "Task completed"}


@router.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):

    task = db.query(Task).filter(Task.id == task_id, Task.user_id == user.id).first()

    db.delete(task)
    db.commit()

    return {"message": "Task deleted"}