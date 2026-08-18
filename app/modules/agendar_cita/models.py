from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class AgendarCita(Base):
    __tablename__ = "agendar_citas"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    id_tratamiento: Mapped[int] = mapped_column(
        ForeignKey("tratamientos.id"),
        nullable=False,
    )

    id_medico: Mapped[int] = mapped_column(
        ForeignKey("medicos.id"),
        nullable=False,
    )

    id_paciente: Mapped[int] = mapped_column(
        ForeignKey("pacientes.id"),
        nullable=False,
    )

    horario_atencion: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    estado: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    fecha_cita: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )