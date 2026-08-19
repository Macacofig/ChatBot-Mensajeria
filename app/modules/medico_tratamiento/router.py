from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.modules.medico_tratamiento.schemas import (
    MedicoResponse,
    MedicoTratamientoCrear,
    MedicoTratamientoResponse,
)
from app.modules.medico_tratamiento.services import (
    MedicoTratamientoService,
)


router = APIRouter(
    prefix="/medico-tratamiento",
    tags=["Médico-Tratamiento"],
)


@router.post(
    "/",
    response_model=MedicoTratamientoResponse,
    status_code=201,
)
async def asignar_medico(
    datos: MedicoTratamientoCrear,
    db: AsyncSession = Depends(get_db),
):
    service = MedicoTratamientoService(db)

    relacion = await service.asignar_medico(
        id_medico=datos.id_medico,
        id_tratamiento=datos.id_tratamiento,
    )

    return relacion


@router.get(
    "/tratamiento/{tratamiento_id}",
    response_model=list[MedicoTratamientoResponse],
)
async def obtener_relaciones_por_tratamiento(
    tratamiento_id: int,
    db: AsyncSession = Depends(get_db),
):
    service = MedicoTratamientoService(db)

    relaciones = await service.obtener_por_tratamiento(
        tratamiento_id
    )

    return relaciones


@router.get(
    "/tratamiento/{tratamiento_id}/medicos",
    response_model=list[MedicoResponse],
)
async def obtener_medicos_por_tratamiento(
    tratamiento_id: int,
    db: AsyncSession = Depends(get_db),
):
    service = MedicoTratamientoService(db)

    medicos = await service.obtener_medicos_por_tratamiento(
        tratamiento_id
    )

    return medicos


@router.get(
    "/{relacion_id}",
    response_model=MedicoTratamientoResponse,
)
async def obtener_relacion(
    relacion_id: int,
    db: AsyncSession = Depends(get_db),
):
    service = MedicoTratamientoService(db)

    relacion = await service.obtener_por_id(
        relacion_id
    )

    if relacion is None:
        raise HTTPException(
            status_code=404,
            detail="Relación médico-tratamiento no encontrada",
        )

    return relacion