from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.medico.models import Medico
from app.modules.medico_tratamiento.models import MedicoTratamiento
from app.modules.medico_tratamiento.repository import (
    MedicoTratamientoRepository,
)


class MedicoTratamientoService:

    def __init__(self, session: AsyncSession):
        self.repository = MedicoTratamientoRepository(session)

    async def obtener_por_id(
        self,
        relacion_id: int,
    ) -> MedicoTratamiento | None:

        return await self.repository.get_by_id(relacion_id)

    async def obtener_por_tratamiento(
        self,
        tratamiento_id: int,
    ) -> list[MedicoTratamiento]:

        return await self.repository.get_by_tratamiento(
            tratamiento_id
        )

    async def obtener_medicos_por_tratamiento(
        self,
        tratamiento_id: int,
    ) -> list[Medico]:

        return await self.repository.get_medicos_by_tratamiento(
            tratamiento_id
        )

    async def asignar_medico(
        self,
        id_medico: int,
        id_tratamiento: int,
    ) -> MedicoTratamiento:

        return await self.repository.create(
            id_medico=id_medico,
            id_tratamiento=id_tratamiento,
        )