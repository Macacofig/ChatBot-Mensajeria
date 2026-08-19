from datetime import date

from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.paciente.models import Paciente
from app.modules.paciente.repository import PacienteRepository


class PacienteService:

    def __init__(self, session: AsyncSession):
        self.repository = PacienteRepository(session)

    async def obtener_por_telefono(
        self,
        telefono: str,
    ) -> Paciente | None:

        return await self.repository.get_by_telefono(telefono)

    async def obtener_por_id(
        self,
        paciente_id: int,
    ) -> Paciente | None:

        return await self.repository.get_by_id(paciente_id)

    async def crear(
        self,
        nombre: str,
        telefono: str,
        fecha_nacimiento: date | None = None,
    ) -> Paciente:

        paciente_existente = await self.repository.get_by_telefono(
            telefono
        )

        if paciente_existente:
            return paciente_existente

        return await self.repository.create(
            nombre=nombre,
            telefono=telefono,
            fecha_nacimiento=fecha_nacimiento,
        )