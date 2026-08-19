from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.agendar_cita.models import AgendarCita


class AgendarCitaRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def crear(
        self,
        id_tratamiento: int,
        id_medico: int,
        id_paciente: int,
        horario_atencion: str,
        estado: str,
        fecha_cita: datetime,
    ) -> AgendarCita:

        cita = AgendarCita(
            id_tratamiento=id_tratamiento,
            id_medico=id_medico,
            id_paciente=id_paciente,
            horario_atencion=horario_atencion,
            estado=estado,
            fecha_cita=fecha_cita,
        )

        self.db.add(cita)
        await self.db.flush()

        return cita

    async def obtener_por_id(
        self,
        id_cita: int,
    ) -> AgendarCita | None:

        result = await self.db.execute(
            select(AgendarCita).where(
                AgendarCita.id == id_cita
            )
        )

        return result.scalar_one_or_none()

    async def obtener_por_paciente(
        self,
        id_paciente: int,
    ) -> list[AgendarCita]:

        result = await self.db.execute(
            select(AgendarCita)
            .where(
                AgendarCita.id_paciente == id_paciente
            )
            .order_by(AgendarCita.fecha_cita.desc())
        )

        return list(result.scalars().all())

    async def obtener_por_medico(
        self,
        id_medico: int,
    ) -> list[AgendarCita]:

        result = await self.db.execute(
            select(AgendarCita)
            .where(
                AgendarCita.id_medico == id_medico
            )
            .order_by(AgendarCita.fecha_cita.asc())
        )

        return list(result.scalars().all())

    async def actualizar_estado(
        self,
        id_cita: int,
        estado: str,
    ) -> AgendarCita | None:

        cita = await self.obtener_por_id(id_cita)

        if cita is None:
            return None

        cita.estado = estado

        await self.db.flush()

        return cita