from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.tratamiento.models import Tratamiento


class TratamientoRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(
        self,
        tratamiento_id: int,
    ) -> Tratamiento | None:

        result = await self.session.execute(
            select(Tratamiento).where(
                Tratamiento.id == tratamiento_id
            )
        )

        return result.scalar_one_or_none()

    async def get_all(self) -> list[Tratamiento]:

        result = await self.session.execute(
            select(Tratamiento)
        )

        return list(result.scalars().all())

    async def get_by_tipo(
        self,
        tipo: str,
    ) -> list[Tratamiento]:

        result = await self.session.execute(
            select(Tratamiento).where(
                Tratamiento.tipo == tipo
            )
        )

        return list(result.scalars().all())

    async def create(
        self,
        nombre: str,
        tipo: str,
        costo,
        descripcion: str | None = None,
    ) -> Tratamiento:

        tratamiento = Tratamiento(
            nombre=nombre,
            tipo=tipo,
            costo=costo,
            descripcion=descripcion,
        )

        self.session.add(tratamiento)

        await self.session.flush()

        return tratamiento