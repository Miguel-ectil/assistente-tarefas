from sqlalchemy import Boolean, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class Tarefa(Base):
    __tablename__ = "tarefas"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    titulo: Mapped[str] = mapped_column(String(80), nullable=False)
    descricao: Mapped[str | None] = mapped_column(Text, nullable=True)

    prioridade: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
        default="media"
    )

    concluida: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False
    )

    categoria: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        default="geral"
    )