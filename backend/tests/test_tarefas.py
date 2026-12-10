
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import app.main as main_module

from app.database.connection import Base, get_db
from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Banco SQLite temporário para cada teste
    database_url = f"sqlite:///{tmp_path / 'test.db'}"

    test_engine = create_engine(
        database_url,
        connect_args={"check_same_thread": False}
    )

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine
    )

    # Cria as tabelas no banco de teste
    Base.metadata.create_all(bind=test_engine)

    # Substitui a conexão usada pelo lifespan da aplicação
    monkeypatch.setattr(main_module, "engine", test_engine)

    # Substitui a dependência do banco
    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    test_engine.dispose()


def test_crud_completo(client):
    # 1. Criar tarefa
    response = client.post(
        "/tarefas",
        json={
            "titulo": "Estudar Pytest",
            "descricao": "Aprender testes automatizados",
            "prioridade": "alta",
            "concluida": False,
            "categoria": "estudos"
        }
    )

    assert response.status_code == 201

    tarefa = response.json()
    tarefa_id = tarefa["id"]

    assert tarefa["titulo"] == "Estudar Pytest"

    # 2. Listar tarefas
    response = client.get("/tarefas")

    assert response.status_code == 200
    assert len(response.json()) == 1

    # 3. Consultar tarefa
    response = client.get(f"/tarefas/{tarefa_id}")

    assert response.status_code == 200
    assert response.json()["id"] == tarefa_id

    # 4. Atualizar parcialmente
    response = client.patch(
        f"/tarefas/{tarefa_id}",
        json={"concluida": True}
    )

    assert response.status_code == 200

    tarefa_atualizada = response.json()

    assert tarefa_atualizada["concluida"] is True
    assert tarefa_atualizada["titulo"] == "Estudar Pytest"
    assert tarefa_atualizada["prioridade"] == "alta"

    # 5. Excluir tarefa
    response = client.delete(f"/tarefas/{tarefa_id}")

    assert response.status_code == 204

    # 6. Confirmar que não existe mais
    response = client.get(f"/tarefas/{tarefa_id}")

    assert response.status_code == 404


@pytest.mark.parametrize(
    "payload",
    [
        {"titulo": "OI"},
        {"titulo": "Estudar Python", "prioridade": "urgente"},
    ]
)
def test_rejeitar_dados_invalidos(client, payload):
    response = client.post("/tarefas", json=payload)

    assert response.status_code == 422
