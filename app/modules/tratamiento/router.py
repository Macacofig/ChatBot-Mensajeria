from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.modules.tratamiento.schemas import (
    TratamientoCrear,
    TratamientoResponse,
)
from app.modules.tratamiento.services import TratamientoService


router = APIRouter(
    prefix="/tratamientos",
    tags=["Tratamientos"],
)


@router.post(
    "/",
    response_model=TratamientoResponse,
    status_code=201,
)
async def crear_tratamiento(
    datos: TratamientoCrear,
    db: AsyncSession = Depends(get_db),
):
    service = TratamientoService(db)

    tratamiento = await service.crear(
        nombre=datos.nombre,
        tipo=datos.tipo,
        costo=datos.costo,
        descripcion=datos.descripcion,
    )

    return tratamiento


@router.get(
    "/",
    response_model=list[TratamientoResponse],
)
async def obtener_tratamientos(
    db: AsyncSession = Depends(get_db),
):
    service = TratamientoService(db)

    tratamientos = await service.obtener_todos()

    return tratamientos


@router.get(
    "/tipo/{tipo}",
    response_model=list[TratamientoResponse],
)
async def obtener_tratamientos_por_tipo(
    tipo: str,
    db: AsyncSession = Depends(get_db),
):
    service = TratamientoService(db)

    tratamientos = await service.obtener_por_tipo(tipo)

    return tratamientos


@router.get(
    "/{tratamiento_id}",
    response_model=TratamientoResponse,
)
async def obtener_tratamiento(
    tratamiento_id: int,
    db: AsyncSession = Depends(get_db),
):
    service = TratamientoService(db)

    tratamiento = await service.obtener_por_id(
        tratamiento_id
    )

    if tratamiento is None:
        raise HTTPException(
            status_code=404,
            detail="Tratamiento no encontrado",
        )

    return tratamiento