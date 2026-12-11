import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from task_mgr.api import app, get_db


@pytest.fixture
def client(db_session: Session):  # função fixture do pytest que fornece um cliente de teste para a API FastAPI
    def override_get_db():
        """
        Função que substitui a dependência get_db da API FastAPI para fornecer a sessão de banco de dados de teste.
        """

        try:
            yield db_session  # Fornece a sessão de banco de dados de teste para os endpoints da API
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db  # Substitui a dependência get_db da API FastAPI pela função override_get_db, garantindo que os endpoints da API usem a sessão de banco de dados de teste
    with TestClient(app) as tc:
        yield tc
    app.dependency_overrides.clear()  # Limpa as substituições de dependência após o teste, garantindo que a API FastAPI volte ao seu estado original

def test_create_and_get_task_endpoint(client: TestClient):
    # Testa a criação de uma tarefa
    task_list_response = client.post("/task-list", json={"name":"Test Task List"})
    assert task_list_response.status_code == 201
    payload = {"title": "FastAPI Test Task", 
               "description": "This is a test task", 
               "priority": "high",
               "task_list_id": task_list_response.json()["id"]}
    response = client.post("/tasks", json=payload)
    assert response.status_code == 201
    task_data = response.json()
    assert task_data["id"] is not None
    assert task_data["title"] == "FastAPI Test Task"
    assert task_data["description"] == "This is a test task"
    assert task_data["priority"] == "high"
    assert task_data["completed"] is False
    assert task_data["task_list_id"] == 1

    # Testa a recuperação da tarefa criada
    task_id = task_data["id"]
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    retrieved_task_data = response.json()
    assert retrieved_task_data["id"] == task_id
    assert retrieved_task_data["title"] == "FastAPI Test Task"

def test_get_task_not_found(client: TestClient):
    # Testa a recuperação de uma tarefa inexistente
    response = client.get("/tasks/9999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

def test_patch_and_delete_task_endpoint(client: TestClient):
    # Cria uma tarefa para testar a atualização e exclusão
    task_list_response = client.post("/task-list", json={"name":"Test Task List"})
    assert task_list_response.status_code == 201
    payload = {"title": "Task to Update and Delete", 
               "description": "This task will be updated and deleted", 
               "priority": "medium",
               "task_list_id": task_list_response.json()["id"]}
    response = client.post("/tasks", json=payload)
    assert response.status_code == 201
    task_data = response.json()
    task_id = task_data["id"]

    # Testa a atualização da tarefa
    update_payload = {"title": "Updated Task Title", "completed": True}
    response = client.patch(f"/tasks/{task_id}", json=update_payload)
    assert response.status_code == 200
    updated_task_data = response.json()
    assert updated_task_data["title"] == "Updated Task Title"
    assert updated_task_data["completed"] is True

    # Testa a exclusão da tarefa
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204

    # Verifica se a tarefa foi realmente excluída
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 404

def test_create_and_get_task_list_endpoint(client: TestClient):
    payload = {"name": "Test List of Tasks"}
    response = client.post("/task-list", json=payload)
    assert response.status_code == 201
    task_list_data = response.json()
    assert task_list_data["id"] is not None
    assert task_list_data["name"] == "Test List of Tasks"
    
    task_list_id = task_list_data["id"]
    response = client.get(f"/task-list/{task_list_id}")
    assert response.status_code == 200
    retrived_data = response.json()
    assert retrived_data["id"] == task_list_id
    assert retrived_data["name"] == "Test List of Tasks"
    
def test_patch_and_delete_task_list(client: TestClient):
    payload = {"name": "Task List"}
    response = client.post("/task-list", json=payload)
    assert response.status_code == 201    
    task_list_id = response.json()["id"]
    update_payload = {"name": "Task List UPDATED"}
    response = client.patch(f"/task-list/{task_list_id}", json=update_payload)
    assert response.status_code == 200
    updated_task_list_data = response.json()
    assert updated_task_list_data["name"] == "Task List UPDATED"
    
    response = client.delete(f"/task-list/{task_list_id}")
    # assert response.status_code == 204
    
    # response = client.get(f"/task-list/{task_list_id}")
    # assert response.status_code == 404