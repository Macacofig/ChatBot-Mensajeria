from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.modules.fuente.schemas import (
    FuenteRegistrarUsuario,
    FuenteResponse,
)
from app.modules.fuente.services import FuenteService


router = APIRouter(
    prefix="/fuentes",
    tags=["Fuentes"],
)


@router.get(
    "/{fuente_id}",
    response_model=FuenteResponse,
)
async def obtener_fuente(
    fuente_id: int,
    db: AsyncSession = Depends(get_db),
):
    service = FuenteService(db)

    fuente = await service.obtener_por_id(fuente_id)

    if fuente is None:
        raise HTTPException(
            status_code=404,
            detail="Fuente no encontrada",
        )

    return fuente


@router.get(
    "/nombre/{nombre}",
    response_model=FuenteResponse,
)
async def obtener_fuente_por_nombre(
    nombre: str,
    db: AsyncSession = Depends(get_db),
):
    service = FuenteService(db)

    fuente = await service.obtener_por_nombre(nombre)

    if fuente is None:
        raise HTTPException(
            status_code=404,
            detail="Fuente no encontrada",
        )

    return fuente


@router.post(
    "/usuario",
    response_model=FuenteResponse,
)
async def registrar_usuario(
    datos: FuenteRegistrarUsuario,
    db: AsyncSession = Depends(get_db),
):
    service = FuenteService(db)

    fuente = await service.registrar_usuario(
        nombre=datos.nombre,
        tipo=datos.tipo,
        es_usuario_nuevo=datos.es_usuario_nuevo,
    )

    return fuente