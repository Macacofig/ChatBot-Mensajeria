from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.conversacion.models import Conversacion


class ConversacionRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def crear(
        self,
        id_paciente: int,
        nombre_persona_atendida: str | None = None,
        dolencia: str | None = None,
        contexto: str | None = None,
        prioridad: str | None = None,
        categoria: str | None = None,
        motivo_derivacion_humano: str | None = None,
    ) -> Conversacion:

        conversacion = Conversacion(
            id_paciente=id_paciente,
            nombre_persona_atendida=nombre_persona_atendida,
            dolencia=dolencia,
            contexto=contexto,
            prioridad=prioridad,
            categoria=categoria,
            motivo_derivacion_humano=motivo_derivacion_humano,
        )

        self.db.add(conversacion)
        await self.db.flush()

        return conversacion

    async def obtener_por_id(
        self,
        id_conversacion: int,
    ) -> Conversacion | None:

        result = await self.db.execute(
            select(Conversacion).where(
                Conversacion.id == id_conversacion
            )
        )

        return result.scalar_one_or_none()

    async def obtener_por_paciente(
        self,
        id_paciente: int,
    ) -> list[Conversacion]:

        result = await self.db.execute(
            select(Conversacion)
            .where(Conversacion.id_paciente == id_paciente)
            .order_by(Conversacion.id.desc())
        )

        return list(result.scalars().all())

    async def actualizar(
        self,
        id_conversacion: int,
        **campos,
    ) -> Conversacion | None:

        conversacion = await self.obtener_por_id(id_conversacion)

        if conversacion is None:
            return None

        for campo, valor in campos.items():
            if hasattr(conversacion, campo):
                setattr(conversacion, campo, valor)

        await self.db.flush()

        return conversacion