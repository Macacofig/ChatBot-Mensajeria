from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.medico.models import Medico


class MedicoRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(
        self,
        medico_id: int,
    ) -> Medico | None:

        result = await self.session.execute(
            select(Medico).where(
                Medico.id == medico_id
            )
        )

        return result.scalar_one_or_none()

    async def get_all(self) -> list[Medico]:

        result = await self.session.execute(
            select(Medico)
        )

        return list(result.scalars().all())

    async def get_available(self) -> list[Medico]:

        result = await self.session.execute(
            select(Medico).where(
                Medico.esta_disponible.is_(True)
            )
        )

        return list(result.scalars().all())

    async def create(
        self,
        nombre: str,
        telefono: str,
        horario: str,
        esta_disponible: bool = True,
    ) -> Medico:

        medico = Medico(
            nombre=nombre,
            telefono=telefono,
            horario=horario,
            esta_disponible=esta_disponible,
        )

        self.session.add(medico)

        await self.session.flush()

        return medico