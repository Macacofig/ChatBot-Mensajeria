from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.paciente.models import Paciente


class PacienteRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, paciente_id: int) -> Paciente | None:
        result = await self.session.execute(
            select(Paciente).where(Paciente.id == paciente_id)
        )

        return result.scalar_one_or_none()

    async def get_by_telefono(self, telefono: str) -> Paciente | None:
        result = await self.session.execute(
            select(Paciente).where(Paciente.telefono == telefono)
        )

        return result.scalar_one_or_none()

    async def create(
        self,
        nombre: str,
        telefono: str,
        fecha_nacimiento=None,
    ) -> Paciente:

        paciente = Paciente(
            nombre=nombre,
            telefono=telefono,
            fecha_nacimiento=fecha_nacimiento,
        )

        self.session.add(paciente)

        await self.session.flush()

        return paciente