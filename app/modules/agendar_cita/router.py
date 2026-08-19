from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.modules.agendar_cita.schemas import (
    AgendarCitaActualizarEstado,
    AgendarCitaCrear,
    AgendarCitaResponse,
)
from app.modules.agendar_cita.services import AgendarCitaService


router = APIRouter(
    prefix="/citas",
    tags=["Agendar Citas"],
)


@router.post(
    "/",
    response_model=AgendarCitaResponse,
    status_code=status.HTTP_201_CREATED,
)
async def crear_cita(
    datos: AgendarCitaCrear,
    db: AsyncSession = Depends(get_db),
):
    service = AgendarCitaService(db)

    return await service.crear(
        id_tratamiento=datos.id_tratamiento,
        id_medico=datos.id_medico,
        id_paciente=datos.id_paciente,
        horario_atencion=datos.horario_atencion,
        estado=datos.estado,
        fecha_cita=datos.fecha_cita,
    )


@router.get(
    "/{id_cita}",
    response_model=AgendarCitaResponse,
)
async def obtener_cita(
    id_cita: int,
    db: AsyncSession = Depends(get_db),
):
    service = AgendarCitaService(db)

    cita = await service.obtener_por_id(id_cita)

    if cita is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cita no encontrada",
        )

    return cita


@router.get(
    "/paciente/{id_paciente}",
    response_model=list[AgendarCitaResponse],
)
async def obtener_citas_por_paciente(
    id_paciente: int,
    db: AsyncSession = Depends(get_db),
):
    service = AgendarCitaService(db)

    return await service.obtener_por_paciente(
        id_paciente
    )


@router.get(
    "/medico/{id_medico}",
    response_model=list[AgendarCitaResponse],
)
async def obtener_citas_por_medico(
    id_medico: int,
    db: AsyncSession = Depends(get_db),
):
    service = AgendarCitaService(db)

    return await service.obtener_por_medico(
        id_medico
    )


@router.patch(
    "/{id_cita}/estado",
    response_model=AgendarCitaResponse,
)
async def actualizar_estado_cita(
    id_cita: int,
    datos: AgendarCitaActualizarEstado,
    db: AsyncSession = Depends(get_db),
):
    service = AgendarCitaService(db)

    cita = await service.actualizar_estado(
        id_cita=id_cita,
        estado=datos.estado,
    )

    if cita is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cita no encontrada",
        )

    return cita