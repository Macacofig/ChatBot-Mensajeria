from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Fuente(Base):
    __tablename__ = "fuentes"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    nombre: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    tipo: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    cantidad_usuarios: Mapped[int] = mapped_column(
        nullable=False,
        default=0,
    )

    cantidad_usuarios_nuevos: Mapped[int] = mapped_column(
        nullable=False,
        default=0,
    )