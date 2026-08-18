from sqlalchemy import Boolean, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Medico(Base):
    __tablename__ = "medicos"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(150), nullable=False)
    telefono: Mapped[str] = mapped_column(String(30), nullable=False)
    horario: Mapped[str] = mapped_column(Text, nullable=False)
    esta_disponible: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )