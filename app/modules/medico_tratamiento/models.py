from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class MedicoTratamiento(Base):
    __tablename__ = "medico_tratamiento"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    id_medico: Mapped[int] = mapped_column(
        ForeignKey("medicos.id"),
        nullable=False,
    )

    id_tratamiento: Mapped[int] = mapped_column(
        ForeignKey("tratamientos.id"),
        nullable=False,
    )