from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.modules.paciente.schemas import (
    PacienteCrear,
    PacienteResponse,
)
from app.modules.paciente.services import PacienteService


router = APIRouter(
    prefix="/pacientes",
    tags=["Pacientes"],
)


@router.post(
    "/",
    response_model=PacienteResponse,
    status_code=201,
)
async def crear_paciente(
    datos: PacienteCrear,
    db: AsyncSession = Depends(get_db),
):
    service = PacienteService(db)

    paciente = await service.crear(
        nombre=datos.nombre,
        telefono=datos.telefono,
        fecha_nacimiento=datos.fecha_nacimiento,
    )

    await db.commit()

    return paciente


@router.get(
    "/{paciente_id}",
    response_model=PacienteResponse,
)
async def obtener_paciente(
    paciente_id: int,
    db: AsyncSession = Depends(get_db),
):
    service = PacienteService(db)

    paciente = await service.obtener_por_id(
        paciente_id
    )

    if paciente is None:
        raise HTTPException(
            status_code=404,
            detail="Paciente no encontrado",
        )

    return paciente


@router.get(
    "/telefono/{telefono}",
    response_model=PacienteResponse,
)
async def obtener_paciente_por_telefono(
    telefono: str,
    db: AsyncSession = Depends(get_db),
):
    service = PacienteService(db)

    paciente = await service.obtener_por_telefono(
        telefono
    )

    if paciente is None:
        raise HTTPException(
            status_code=404,
            detail="Paciente no encontrado",
        )

    return paciente