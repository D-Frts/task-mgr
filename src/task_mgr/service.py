from sqlalchemy import select, update
from sqlalchemy.orm import Session
from .models import Task
from .schemas import TaskCreate, TaskResponse, TaskUpdate

def create_task(db: Session, payload: TaskCreate) -> TaskResponse:
    new_task = Task(
        # title=payload.title.strip(), # ignorar essa linha, pois o validador de campo já faz o strip do título em schemas.py
        title=payload.title,
        description=payload.description,
        completed=payload.completed,
        priority=payload.priority
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return TaskResponse.model_validate(new_task)
  
def list_tasks(db: Session) -> list[TaskResponse]:
    tasks = db.scalars(select(Task).order_by(Task.id)).all()
    return [TaskResponse.model_validate(task) for task in tasks]

def get_task(db: Session, task_id: int) -> TaskResponse | None:
    task = db.get(Task, task_id)
    if task is None:
        return None
    return TaskResponse.model_validate(task)

def get_task_by_title(db: Session, title: str) -> TaskResponse | None:
    task = db.scalars(select(Task).where(Task.title == title)).first()
    if task is None:
        return None
    return TaskResponse.model_validate(task)

def update_task(db: Session, task_id: int, payload: TaskUpdate) -> TaskResponse | None:
    task = db.get(Task, task_id)
    if task is None:
        return None 
    to_update_data = payload.model_dump(exclude_unset=True)
    for key, value in to_update_data.items():
        setattr(task, key, value)
    db.commit()
    db.refresh(task)
    return TaskResponse.model_validate(task)
'''
def update_task2(db: Session, task_id: int, payload: TaskUpdate) -> TaskResponse | None:
    task = db.get(Task, task_id)
    if task is None:
        return None
    
    values = payload.model_dump(exclude_unset=True)
    
    if not values:
        raise ValueError("No fields to update")
    
    stmt = (update(Task)
            .where(Task.id == task_id)
            .values(**values)
            .execution_options(synchronize_session="fetch"))
    db.execute(stmt)
    db.commit()
    db.refresh(task)
    return TaskResponse.model_validate(task)
'''
def delete_task(db: Session, task_id: int) -> bool:
    task = db.get(Task, task_id)
    if task is None:
        return False
    db.delete(task)
    db.commit()
    return True

