from sqlalchemy.orm import Session

from app.models.tarefa import Tarefa
from app.schemas.tarefa import TarefaCreate, TarefaUpdate


def criar_tarefa(db: Session, dados: TarefaCreate):
    tarefa = Tarefa(**dados.model_dump())

    db.add(tarefa)
    db.commit()
    db.refresh(tarefa)

    return tarefa


def listar_tarefas(db: Session):
    return db.query(Tarefa).order_by(Tarefa.id.desc()).all()


def buscar_tarefa(db: Session, tarefa_id: int):
    return db.query(Tarefa).filter(Tarefa.id == tarefa_id).first()


def atualizar_tarefa(
    db: Session,
    tarefa: Tarefa,
    dados: TarefaUpdate
):
    atualizacoes = dados.model_dump(exclude_unset=True)

    for campo, valor in atualizacoes.items():
        setattr(tarefa, campo, valor.value if hasattr(valor, "value") else valor)

    db.commit()
    db.refresh(tarefa)

    return tarefa


def excluir_tarefa(db: Session, tarefa: Tarefa):
    db.delete(tarefa)
    db.commit()