from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.cliente.models import Cliente


class ClienteRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, cliente_id: int) -> Cliente | None:
        result = await self.session.execute(
            select(Cliente).where(Cliente.id == cliente_id)
        )

        return result.scalar_one_or_none()

    async def get_by_telefono(self, telefono: str) -> Cliente | None:
        result = await self.session.execute(
            select(Cliente).where(Cliente.telefono == telefono)
        )

        return result.scalar_one_or_none()

    async def create(
        self,
        telefono: str,
        id_paciente: int | None = None,
    ) -> Cliente:

        cliente = Cliente(
            telefono=telefono,
            id_paciente=id_paciente,
        )

        self.session.add(cliente)

        await self.session.flush()

        return cliente

    async def incrementar_usos(self, cliente: Cliente) -> Cliente:
        cliente.cantidad_usos_app += 1

        await self.session.flush()

        return cliente

    async def incrementar_citas(self, cliente: Cliente) -> Cliente:
        cliente.cantidad_citas += 1

        await self.session.flush()

        return cliente