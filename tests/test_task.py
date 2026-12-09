import pytest
from pydantic import ValidationError
from sqlalchemy import StaticPool, create_engine
from sqlalchemy.orm import sessionmaker, Session
from task_mgr.database import Base
from task_mgr.schemas import TaskCreate, TaskUpdate
from task_mgr.service import create_task, delete_task, get_task, get_task_by_title, list_tasks, update_task

@pytest.fixture() # @pytest.fixture decorator para indicar que esta função é um fixture do pytest
def db_session() -> Session: 
    # Configuração do banco de dados em memória para testes
    engine = create_engine("sqlite:///:memory:", 
                           connect_args={"check_same_thread": False}, 
                           poolclass=StaticPool) # Engine de banco de dados SQLite em memória para testes
    Base.metadata.create_all(bind=engine) # Cria todas as tabelas do banco de dados definidas no modelo Base
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False) # Cria uma fábrica de sessões de banco de dados usando a conexão criada
    session = TestingSessionLocal() # Cria uma sessão de banco de dados usando a fábrica de sessões criada

    try:
        yield session # Fornece a sessão de banco de dados para os testes
    finally:
        session.close() # Fecha a sessão de banco de dados
        Base.metadata.drop_all(bind=engine) # Remove todas as tabelas do banco de dados após os testes
      
def test_create_task(db_session: Session):
    payload = TaskCreate(title="Test Task  ", 
                           description="This is a test task", 
                           priority="high") # Cria um payload de teste para criar uma nova tarefa
    task = create_task(db_session, payload) # Cria uma nova tarefa usando a função create_task e o payload fornecido
    assert task.id is not None # Verifica se a tarefa criada possui um ID (ou seja, foi salva no banco de dados)
    assert task.title == "Test Task" # Verifica se o título da tarefa criada é igual ao título fornecido no payload
    assert task.description == "This is a test task" # Verifica se a descrição da tarefa criada é igual à descrição fornecida no payload
    assert task.priority == "high" # Verifica se a prioridade da tarefa criada é igual à prioridade fornecida no payload
    assert task.completed is False # Verifica se a tarefa criada não está marcada como concluída (completed) por padrão
    
def test_list_tasks(db_session: Session):
    payload1 = TaskCreate(title="Task 1", description="First task", priority="low") # Cria um payload de teste para a primeira tarefa
    payload2 = TaskCreate(title="Task 2", description="Second task", priority="medium") # Cria um payload de teste para a segunda tarefa
    create_task(db_session, payload1) # Cria a primeira tarefa usando a função create_task e o payload fornecido
    create_task(db_session, payload2) # Cria a segunda tarefa usando a função create_task e o payload fornecido
    tasks = list_tasks(db_session) # Lista todas as tarefas usando a função list_tasks
    assert len(tasks) == 2 # Verifica se o número de tarefas retornadas é igual a 2 (ou seja, ambas as tarefas foram criadas com sucesso)
    
def test_get_task(db_session: Session):
    payload = TaskCreate(title="Test Task", description="This is a test task", priority="high")
    task = create_task(db_session, payload)
    retrieved_task = get_task(db_session, task.id)
    assert retrieved_task is not None
    assert retrieved_task.id == task.id
    assert retrieved_task.title == task.title
    
def test_get_task_by_wrong_id(db_session: Session):
    retrieved_task = get_task(db_session, 999) # Tenta recuperar uma tarefa com um ID que não existe no banco de dados
    assert retrieved_task is None # Verifica se a tarefa recuperada é None (ou seja, não foi encontrada)
    
def test_get_task_by_title(db_session: Session):
    payload = TaskCreate(title="Unique Task", description="This is a unique task", priority="medium")
    create_task(db_session, payload)
    retrieved_task = get_task_by_title(db_session, "Unique Task")
    assert retrieved_task is not None
    assert retrieved_task.title == "Unique Task"

def test_get_task_by_wrong_title(db_session: Session):
    retrieved_task = get_task_by_title(db_session, "Nonexistent Task") # Tenta recuperar uma tarefa com um título que não existe no banco de dados
    assert retrieved_task is None # Verifica se a tarefa recuperada é None (ou seja, não foi encontrada)
    
def test_create_task_invalid_title():
    with pytest.raises(ValidationError):
        TaskCreate(title="A", description="Test task", priority="high") # Cria um payload de teste com título inválido
    
    
def test_get_task_by_title(db_session: Session):
    payload = TaskCreate(title="Unique Task  ", description="This is a unique task", priority="medium")
    create_task(db_session, payload)
    retrieved_task = get_task_by_title(db_session, "Unique Task")
    assert retrieved_task is not None
    assert retrieved_task.title == "Unique Task"
    
def test_update_task(db_session: Session):
    payload = TaskCreate(title="Old Task", description="This is an old task", priority="low")
    task = create_task(db_session, payload)
    
    update_payload = TaskUpdate(title="Updated Task Title")
    updated_task = update_task(db_session, task.id, update_payload)
    
    assert updated_task is not None
    assert updated_task.title == "Updated Task Title"
    assert updated_task.description == "This is an old task"
    assert updated_task.priority == "low"
    
    updated_task = update_task(db_session, task.id, TaskUpdate(priority="high"))
    assert updated_task.priority == "high"

def test_update_task_empty_payload(db_session: Session):
    payload = TaskCreate(title="Task to Update", description="This task will be updated", priority="medium")
    task = create_task(db_session, payload)
    
    update_payload = TaskUpdate()  # payload vazio
    updated_task = update_task(db_session, task.id, update_payload)
    
    assert updated_task is not None # Verifica se a tarefa atualizada não é None (ou seja, foi encontrada e atualizada com sucesso)
    assert updated_task.id == task.id # Verifica se o ID da tarefa atualizada é igual ao ID da tarefa original (ou seja, a mesma tarefa foi atualizada)
    assert updated_task.title == "Task to Update" # Verifica se o título da tarefa atualizada é igual ao título da tarefa original (ou seja, não foi alterado)
    assert updated_task.description == "This task will be updated" # Verifica se a descrição da tarefa atualizada é igual à descrição da tarefa original (ou seja, não foi alterada)
    assert updated_task.priority == "medium" # Verifica se a prioridade da tarefa atualizada é igual à prioridade da tarefa original (ou seja, não foi alterada)
  
def test_delete_task(db_session: Session):
    payload = TaskCreate(title="Task to Delete", description="This task will be deleted", priority="medium")
    task = create_task(db_session, payload)
    
    delete_result = delete_task(db_session, task.id)
    assert delete_result is True
    
    deleted_task = get_task(db_session, task.id)
    assert deleted_task is None

def test_delete_nonexistent_task(db_session: Session):
    delete_result = delete_task(db_session, 999) # Tenta deletar uma tarefa com um ID que não existe no banco de dados
    assert delete_result is False # Verifica se o resultado da tentativa de deleção é False (ou seja, a tarefa não foi encontrada e não foi deletada)
    
    
    
    