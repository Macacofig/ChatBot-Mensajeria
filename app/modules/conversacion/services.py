from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.conversacion.models import Conversacion
from app.modules.conversacion.repository import ConversacionRepository


class ConversacionService:

    def __init__(self, session: AsyncSession):
        self.repository = ConversacionRepository(session)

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

        return await self.repository.crear(
            id_paciente=id_paciente,
            nombre_persona_atendida=nombre_persona_atendida,
            dolencia=dolencia,
            contexto=contexto,
            prioridad=prioridad,
            categoria=categoria,
            motivo_derivacion_humano=motivo_derivacion_humano,
        )

    async def obtener_por_id(
        self,
        id_conversacion: int,
    ) -> Conversacion | None:

        return await self.repository.obtener_por_id(
            id_conversacion
        )

    async def obtener_por_paciente(
        self,
        id_paciente: int,
    ) -> list[Conversacion]:

        return await self.repository.obtener_por_paciente(
            id_paciente
        )

    async def actualizar(
        self,
        id_conversacion: int,
        **campos,
    ) -> Conversacion | None:

        return await self.repository.actualizar(
            id_conversacion,
            **campos,
        )