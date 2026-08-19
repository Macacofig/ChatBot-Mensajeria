from decimal import Decimal

from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.tratamiento.models import Tratamiento
from app.modules.tratamiento.repository import TratamientoRepository


class TratamientoService:

    def __init__(self, session: AsyncSession):
        self.repository = TratamientoRepository(session)

    async def obtener_por_id(
        self,
        tratamiento_id: int,
    ) -> Tratamiento | None:

        return await self.repository.get_by_id(tratamiento_id)

    async def obtener_todos(self) -> list[Tratamiento]:

        return await self.repository.get_all()

    async def obtener_por_tipo(
        self,
        tipo: str,
    ) -> list[Tratamiento]:

        return await self.repository.get_by_tipo(tipo)

    async def crear(
        self,
        nombre: str,
        tipo: str,
        costo: Decimal,
        descripcion: str | None = None,
    ) -> Tratamiento:

        return await self.repository.create(
            nombre=nombre,
            tipo=tipo,
            costo=costo,
            descripcion=descripcion,
        )