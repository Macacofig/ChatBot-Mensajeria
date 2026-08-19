from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.modules.cliente.schemas import (
    ClienteRegistrarUso,
    ClienteResponse,
)
from app.modules.cliente.services import ClienteService


router = APIRouter(
    prefix="/clientes",
    tags=["Clientes"],
)


@router.get(
    "/{cliente_id}",
    response_model=ClienteResponse,
)
async def obtener_cliente(
    cliente_id: int,
    db: AsyncSession = Depends(get_db),
):
    service = ClienteService(db)

    cliente = await service.obtener_por_id(cliente_id)

    if cliente is None:
        raise HTTPException(
            status_code=404,
            detail="Cliente no encontrado",
        )

    return cliente


@router.get(
    "/telefono/{telefono}",
    response_model=ClienteResponse,
)
async def obtener_cliente_por_telefono(
    telefono: str,
    db: AsyncSession = Depends(get_db),
):
    service = ClienteService(db)

    cliente = await service.obtener_por_telefono(telefono)

    if cliente is None:
        raise HTTPException(
            status_code=404,
            detail="Cliente no encontrado",
        )

    return cliente


@router.post(
    "/uso",
    response_model=ClienteResponse,
)
async def registrar_uso(
    datos: ClienteRegistrarUso,
    db: AsyncSession = Depends(get_db),
):
    service = ClienteService(db)

    cliente = await service.registrar_uso(
        telefono=datos.telefono,
        id_paciente=datos.id_paciente,
    )

    return cliente


@router.post(
    "/{cliente_id}/registrar-cita",
    response_model=ClienteResponse,
)
async def registrar_cita(
    cliente_id: int,
    db: AsyncSession = Depends(get_db),
):
    service = ClienteService(db)

    cliente = await service.obtener_por_id(cliente_id)

    if cliente is None:
        raise HTTPException(
            status_code=404,
            detail="Cliente no encontrado",
        )

    cliente = await service.registrar_cita(cliente)

    return cliente