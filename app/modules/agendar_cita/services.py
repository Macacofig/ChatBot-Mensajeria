from datetime import datetime

from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.agendar_cita.models import AgendarCita
from app.modules.agendar_cita.repository import AgendarCitaRepository


class AgendarCitaService:

    def __init__(self, session: AsyncSession):
        self.repository = AgendarCitaRepository(session)

    async def crear(
        self,
        id_tratamiento: int,
        id_medico: int,
        id_paciente: int,
        horario_atencion: str,
        estado: str,
        fecha_cita: datetime,
    ) -> AgendarCita:

        return await self.repository.crear(
            id_tratamiento=id_tratamiento,
            id_medico=id_medico,
            id_paciente=id_paciente,
            horario_atencion=horario_atencion,
            estado=estado,
            fecha_cita=fecha_cita,
        )

    async def obtener_por_id(
        self,
        id_cita: int,
    ) -> AgendarCita | None:

        return await self.repository.obtener_por_id(id_cita)

    async def obtener_por_paciente(
        self,
        id_paciente: int,
    ) -> list[AgendarCita]:

        return await self.repository.obtener_por_paciente(
            id_paciente
        )

    async def obtener_por_medico(
        self,
        id_medico: int,
    ) -> list[AgendarCita]:

        return await self.repository.obtener_por_medico(
            id_medico
        )

    async def actualizar_estado(
        self,
        id_cita: int,
        estado: str,
    ) -> AgendarCita | None:

        return await self.repository.actualizar_estado(
            id_cita=id_cita,
            estado=estado,
        )