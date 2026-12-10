
from pydantic import BaseModel, Field
from enum import Enum
from pydantic import BaseModel, Field, ConfigDict


class Prioridade(str, Enum):
    baixa = "baixa"
    media = "media"
    alta = "alta"
    
class TarefaCreate(BaseModel):
    titulo: str = Field(
        min_length=3,
        max_length=80,
        description="Título da tarefa"
    )

    descricao: str | None = None
    prioridade: Prioridade = Prioridade.media
    concluida: bool = False
    categoria: str = "geral"


class TarefaUpdate(BaseModel):
    titulo: str | None = Field(
        default=None,
        min_length=3,
        max_length=80
    )

    descricao: str | None = None
    prioridade: Prioridade | None = None
    concluida: bool | None = None
    categoria: str | None = None
    
    
class TarefaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    titulo: str
    descricao: str | None = None
    prioridade: Prioridade
    concluida: bool
    categoria: str