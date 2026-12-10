from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import Base, engine, get_db
from app.models.tarefa import Tarefa
from app.schemas.tarefa import TarefaCreate, TarefaUpdate, TarefaResponse
from app.services import tarefa_service


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Assistente de Tarefas",
    description="API para gerenciamento inteligente de tarefas",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def home():
    return {
        "message": "Backend do Assistente de Tarefas está funcionando!",
        "status": "online"
    }


@app.post(
    "/tarefas",
    response_model=TarefaResponse,
    status_code=status.HTTP_201_CREATED
)
def criar_tarefa(
    dados: TarefaCreate,
    db: Session = Depends(get_db)
):
    return tarefa_service.criar_tarefa(db, dados)


@app.get("/tarefas", response_model=list[TarefaResponse])
def listar_tarefas(db: Session = Depends(get_db)):
    return tarefa_service.listar_tarefas(db)


@app.get("/tarefas/{tarefa_id}", response_model=TarefaResponse)
def buscar_tarefa(
    tarefa_id: int,
    db: Session = Depends(get_db)
):
    tarefa = tarefa_service.buscar_tarefa(db, tarefa_id)

    if not tarefa:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada"
        )

    return tarefa


@app.patch("/tarefas/{tarefa_id}", response_model=TarefaResponse)
def atualizar_tarefa(
    tarefa_id: int,
    dados: TarefaUpdate,
    db: Session = Depends(get_db)
):
    tarefa = tarefa_service.buscar_tarefa(db, tarefa_id)

    if not tarefa:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada"
        )

    return tarefa_service.atualizar_tarefa(db, tarefa, dados)


@app.delete("/tarefas/{tarefa_id}", status_code=status.HTTP_204_NO_CONTENT)
def excluir_tarefa(
    tarefa_id: int,
    db: Session = Depends(get_db)
):
    tarefa = tarefa_service.buscar_tarefa(db, tarefa_id)

    if not tarefa:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada"
        )

    tarefa_service.excluir_tarefa(db, tarefa)