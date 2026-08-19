from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.fuente.models import Fuente
from app.modules.fuente.repository import FuenteRepository


class FuenteService:

    def __init__(self, session: AsyncSession):
        self.repository = FuenteRepository(session)

    async def obtener_por_id(
        self,
        fuente_id: int,
    ) -> Fuente | None:

        return await self.repository.get_by_id(fuente_id)

    async def obtener_por_nombre(
        self,
        nombre: str,
    ) -> Fuente | None:

        return await self.repository.get_by_nombre(nombre)

    async def registrar_usuario(
        self,
        nombre: str,
        tipo: str,
        es_usuario_nuevo: bool,
    ) -> Fuente:

        fuente = await self.repository.get_by_nombre(nombre)

        if fuente is None:
            fuente = await self.repository.create(
                nombre=nombre,
                tipo=tipo,
            )

        await self.repository.incrementar_usuarios(fuente)

        if es_usuario_nuevo:
            await self.repository.incrementar_usuarios_nuevos(fuente)

        return fuente