from fastapi import Depends, FastAPI, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from task_mgr.database import SessionLocal
from task_mgr.models import TaskList
from task_mgr.schemas import TaskCreate, TaskListCreate, TaskListResponse, TaskListUpdate, TaskResponse, TaskUpdate
from task_mgr.service import create_task, create_task_list, delete_task, delete_task_list, get_task, get_task_list, list_tasks, list_tasks_lists, update_task, update_task_list

app = FastAPI(title="Task Manager API", version="1.0.0")


# Dependencia para obter a sessão do banco de dados
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Endpoint para criar uma nova tarefa
@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)  # Define o endpoint para criar uma nova tarefa, especificando o modelo de resposta e o código de status HTTP
def create_task_endpoint(payload: TaskCreate, db: Session = Depends(get_db)):  # Depends é usado para injetar a dependência da sessão do banco de dados
    task = create_task(db, payload)
    return task


@app.get("/tasks", response_model=list[TaskResponse], status_code=status.HTTP_200_OK)  # Define o endpoint para listar todas as tarefas, especificando o modelo de resposta
def list_tasks_endpoint(db: Session = Depends(get_db)):
    tasks = list_tasks(db)
    return tasks


@app.get("/tasks/{task_id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)  # Define o endpoint para obter uma tarefa específica pelo ID
def get_task_endpoint(task_id: int, db: Session = Depends(get_db)):
    task = get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@app.patch("/tasks/{task_id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)  # Define o endpoint para atualizar uma tarefa específica pelo ID
def update_task_endpoint(task_id: int, payload: TaskUpdate, db: Session = Depends(get_db)):
    try:
        task = update_task(db, task_id, payload)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)) from e
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)  # Define o endpoint para deletar uma tarefa específica pelo ID
def delete_task_endpoint(task_id: int, db: Session = Depends(get_db)):
    result = delete_task(db, task_id)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.post("/task-list", response_model=TaskListResponse, status_code=status.HTTP_201_CREATED)  # Define o endpoint para criar uma nova lisa de tarefa, especificando o modelo de resposta e o código de status HTTP
def create_task_list_endpoint(payload: TaskListCreate, db: Session = Depends(get_db)):  # Depends é usado para injetar a dependência da sessão do banco de dados
    task_list = create_task_list(db, payload)
    return task_list

@app.patch("/task-list/{task_list_id}", response_model=TaskListResponse, status_code=status.HTTP_200_OK)  # Define o endpoint para atualizar uma lista de tarefa específica pelo ID
def update_task_list_endpoint(task_list_id: int, payload: TaskListUpdate, db: Session = Depends(get_db)):
    try:
        task_list = update_task_list(db, task_list_id, payload)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)) from e
    if task_list is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task List not found")
    return task_list

@app.get("/task-list/{task_list_id}", response_model=TaskListResponse, status_code=status.HTTP_200_OK)  # Define o endpoint para listar todas as listas de tarefas, especificando o modelo de resposta
def get_task_list_endpoint(task_list_id: int, db: Session = Depends(get_db)):
    task_list= get_task_list(db, task_list_id)
    return task_list

@app.get("/task-list", response_model=list[TaskListResponse], status_code=status.HTTP_200_OK)  # Define o endpoint para listar todas as listas de tarefas, especificando o modelo de resposta
def list_tasks_lists_endpoint(db: Session = Depends(get_db)):
    tasks_lists= list_tasks_lists(db)
    return tasks_lists

@app.delete("/task-list/{task_list_id}", status_code=status.HTTP_204_NO_CONTENT)  # Define o endpoint para deletar uma tarefa específica pelo ID
def delete_task_endpoint(task_list_id: int, db: Session = Depends(get_db)):
    result = delete_task_list(db, task_list_id)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task List not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
