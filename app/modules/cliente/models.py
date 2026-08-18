from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from app.core.database import Base


class Cliente(Base):
    __tablename__ = "clientes"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )
    telefono: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        unique=True,
        index=True,
    )

    id_paciente: Mapped[int | None] = mapped_column(
        ForeignKey("pacientes.id"),
        nullable=True,
    )

    cantidad_usos_app: Mapped[int] = mapped_column(
        nullable=False,
        default=0,
    )

    cantidad_citas: Mapped[int] = mapped_column(
        nullable=False,
        default=0,
    )