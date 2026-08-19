from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.medico.models import Medico
from app.modules.medico.repository import MedicoRepository


class MedicoService:

    def __init__(self, session: AsyncSession):
        self.repository = MedicoRepository(session)

    async def obtener_por_id(
        self,
        medico_id: int,
    ) -> Medico | None:

        return await self.repository.get_by_id(medico_id)

    async def obtener_todos(self) -> list[Medico]:

        return await self.repository.get_all()

    async def obtener_disponibles(self) -> list[Medico]:

        return await self.repository.get_available()

    async def crear(
        self,
        nombre: str,
        telefono: str,
        horario: str,
        esta_disponible: bool = True,
    ) -> Medico:

        return await self.repository.create(
            nombre=nombre,
            telefono=telefono,
            horario=horario,
            esta_disponible=esta_disponible,
        )