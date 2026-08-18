from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Conversacion(Base):
    __tablename__ = "conversaciones"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    id_paciente: Mapped[int] = mapped_column(
        ForeignKey("pacientes.id"),
        nullable=False,
    )

    nombre_persona_atendida: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    dolencia: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    contexto: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    prioridad: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    categoria: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    motivo_derivacion_humano: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )