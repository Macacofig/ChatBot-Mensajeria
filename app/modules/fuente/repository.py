from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.fuente.models import Fuente


class FuenteRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, fuente_id: int) -> Fuente | None:
        result = await self.session.execute(
            select(Fuente).where(Fuente.id == fuente_id)
        )

        return result.scalar_one_or_none()

    async def get_by_nombre(self, nombre: str) -> Fuente | None:
        result = await self.session.execute(
            select(Fuente).where(Fuente.nombre == nombre)
        )

        return result.scalar_one_or_none()

    async def create(
        self,
        nombre: str,
        tipo: str,
    ) -> Fuente:

        fuente = Fuente(
            nombre=nombre,
            tipo=tipo,
        )

        self.session.add(fuente)

        await self.session.flush()

        return fuente

    async def incrementar_usuarios(
        self,
        fuente: Fuente,
    ) -> Fuente:

        fuente.cantidad_usuarios += 1

        await self.session.flush()

        return fuente

    async def incrementar_usuarios_nuevos(
        self,
        fuente: Fuente,
    ) -> Fuente:

        fuente.cantidad_usuarios_nuevos += 1

        await self.session.flush()

        return fuente