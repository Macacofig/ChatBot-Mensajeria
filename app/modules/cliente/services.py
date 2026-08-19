from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.cliente.models import Cliente
from app.modules.cliente.repository import ClienteRepository


class ClienteService:

    def __init__(self, session: AsyncSession):
        self.repository = ClienteRepository(session)

    async def obtener_por_telefono(
        self,
        telefono: str,
    ) -> Cliente | None:

        return await self.repository.get_by_telefono(telefono)

    async def obtener_por_id(
        self,
        cliente_id: int,
    ) -> Cliente | None:

        return await self.repository.get_by_id(cliente_id)

    async def registrar_uso(
        self,
        telefono: str,
        id_paciente: int | None = None,
    ) -> Cliente:

        cliente = await self.repository.get_by_telefono(telefono)

        if cliente is None:
            cliente = await self.repository.create(
                telefono=telefono,
                id_paciente=id_paciente,
            )

        await self.repository.incrementar_usos(cliente)

        return cliente

    async def registrar_cita(
        self,
        cliente: Cliente,
    ) -> Cliente:

        return await self.repository.incrementar_citas(cliente)