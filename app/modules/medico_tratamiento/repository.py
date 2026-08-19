from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.medico.models import Medico
from app.modules.medico_tratamiento.models import MedicoTratamiento


class MedicoTratamientoRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(
        self,
        relacion_id: int,
    ) -> MedicoTratamiento | None:

        result = await self.session.execute(
            select(MedicoTratamiento).where(
                MedicoTratamiento.id == relacion_id
            )
        )

        return result.scalar_one_or_none()

    async def get_by_tratamiento(
        self,
        tratamiento_id: int,
    ) -> list[MedicoTratamiento]:

        result = await self.session.execute(
            select(MedicoTratamiento).where(
                MedicoTratamiento.id_tratamiento
                == tratamiento_id
            )
        )

        return list(result.scalars().all())

    async def get_medicos_by_tratamiento(
        self,
        tratamiento_id: int,
    ) -> list[Medico]:

        result = await self.session.execute(
            select(Medico)
            .join(
                MedicoTratamiento,
                Medico.id == MedicoTratamiento.id_medico,
            )
            .where(
                MedicoTratamiento.id_tratamiento
                == tratamiento_id
            )
        )

        return list(result.scalars().all())

    async def create(
        self,
        id_medico: int,
        id_tratamiento: int,
    ) -> MedicoTratamiento:

        relacion = MedicoTratamiento(
            id_medico=id_medico,
            id_tratamiento=id_tratamiento,
        )

        self.session.add(relacion)

        await self.session.flush()

        return relacion