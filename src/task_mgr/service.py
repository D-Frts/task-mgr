from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import Task, TaskList
from .schemas import TaskCreate, TaskListCreate, TaskListResponse, TaskListUpdate, TaskResponse, TaskUpdate

def TaskListNotFoundError(Exception):
    """Exceção personalizada para indicar que a lista de tarefas não foi encontrada."""
    pass

def create_task(db: Session, payload: TaskCreate) -> TaskResponse:
    # Verifica se a task_list_id fornecida existe no banco de dados
    task_list = db.get(TaskList, payload.task_list_id)
    if task_list is None:
        raise TaskListNotFoundError(f"Task list with id {payload.task_list_id} not found.")
        
    new_task = Task(
        # title=payload.title.strip(), # ignorar essa linha, pois o validador de campo já faz o strip do título em schemas.py
        title=payload.title,
        description=payload.description,
        completed=payload.completed,
        priority=payload.priority,
        task_list_id=payload.task_list_id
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

"""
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
"""


def delete_task(db: Session, task_id: int) -> bool:
    task = db.get(Task, task_id)
    if task is None:
        return False
    db.delete(task)
    db.commit()
    return True

def create_task_list(db: Session, payload: TaskListCreate) -> TaskList:
    new_task_list = TaskList(name=payload.name)
    db.add(new_task_list)
    db.commit()
    db.refresh(new_task_list)
    return new_task_list

def get_task_list(db: Session, task_list_id: int) -> TaskListResponse | None:
    task_list = db.get(TaskList, task_list_id)
    if task_list is None:
        return None
    return TaskListResponse.model_validate(task_list)

def list_tasks_lists(db: Session) -> list[TaskListResponse]:
    task_lists = db.scalars(select(TaskList).order_by(TaskList.id)).all()    
    return [TaskListResponse.model_validate(task_list) for task_list in task_lists]

def update_task_list(db: Session, task_list_id: int, payload: TaskListUpdate) -> TaskListResponse:
    task_list = db.get(TaskList, task_list_id)
    if task_list is None:
        return None
    to_update_data = payload.model_dump(exclude_unset=True)
    for key, value in to_update_data.items():
        setattr(task_list, key, value)
    db.commit()
    db.refresh(task_list)    
    return TaskListResponse.model_validate(task_list)
    
def delete_task_list(db: Session, task_list_id: int) -> bool:
    task_list = db.get(TaskList, task_list_id)
    if task_list is None:
        return False
    db.delete(task_list)
    db.commit()
    return True