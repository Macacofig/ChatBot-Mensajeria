from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.modules.medico.schemas import (
    MedicoCrear,
    MedicoResponse,
)
from app.modules.medico.services import MedicoService


router = APIRouter(
    prefix="/medicos",
    tags=["Médicos"],
)


@router.post(
    "/",
    response_model=MedicoResponse,
    status_code=201,
)
async def crear_medico(
    datos: MedicoCrear,
    db: AsyncSession = Depends(get_db),
):
    service = MedicoService(db)

    medico = await service.crear(
        nombre=datos.nombre,
        telefono=datos.telefono,
        horario=datos.horario,
        esta_disponible=datos.esta_disponible,
    )

    return medico


@router.get(
    "/",
    response_model=list[MedicoResponse],
)
async def obtener_medicos(
    db: AsyncSession = Depends(get_db),
):
    service = MedicoService(db)

    medicos = await service.obtener_todos()

    return medicos


@router.get(
    "/disponibles",
    response_model=list[MedicoResponse],
)
async def obtener_medicos_disponibles(
    db: AsyncSession = Depends(get_db),
):
    service = MedicoService(db)

    medicos = await service.obtener_disponibles()

    return medicos


@router.get(
    "/{medico_id}",
    response_model=MedicoResponse,
)
async def obtener_medico(
    medico_id: int,
    db: AsyncSession = Depends(get_db),
):
    service = MedicoService(db)

    medico = await service.obtener_por_id(medico_id)

    if medico is None:
        raise HTTPException(
            status_code=404,
            detail="Médico no encontrado",
        )

    return medico