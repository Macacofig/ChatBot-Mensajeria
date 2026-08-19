from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.modules.conversacion.schemas import (
    ConversacionActualizar,
    ConversacionCrear,
    ConversacionResponse,
)
from app.modules.conversacion.services import ConversacionService


router = APIRouter(
    prefix="/conversaciones",
    tags=["Conversaciones"],
)


@router.post(
    "/",
    response_model=ConversacionResponse,
    status_code=status.HTTP_201_CREATED,
)
async def crear_conversacion(
    datos: ConversacionCrear,
    db: AsyncSession = Depends(get_db),
):
    service = ConversacionService(db)

    return await service.crear(
        id_paciente=datos.id_paciente,
        nombre_persona_atendida=datos.nombre_persona_atendida,
        dolencia=datos.dolencia,
        contexto=datos.contexto,
        prioridad=datos.prioridad,
        categoria=datos.categoria,
        motivo_derivacion_humano=datos.motivo_derivacion_humano,
    )


@router.get(
    "/{id_conversacion}",
    response_model=ConversacionResponse,
)
async def obtener_conversacion(
    id_conversacion: int,
    db: AsyncSession = Depends(get_db),
):
    service = ConversacionService(db)

    conversacion = await service.obtener_por_id(
        id_conversacion
    )

    if conversacion is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversación no encontrada",
        )

    return conversacion


@router.get(
    "/paciente/{id_paciente}",
    response_model=list[ConversacionResponse],
)
async def obtener_conversaciones_por_paciente(
    id_paciente: int,
    db: AsyncSession = Depends(get_db),
):
    service = ConversacionService(db)

    return await service.obtener_por_paciente(
        id_paciente
    )


@router.patch(
    "/{id_conversacion}",
    response_model=ConversacionResponse,
)
async def actualizar_conversacion(
    id_conversacion: int,
    datos: ConversacionActualizar,
    db: AsyncSession = Depends(get_db),
):
    service = ConversacionService(db)

    campos = datos.model_dump(
        exclude_unset=True
    )

    conversacion = await service.actualizar(
        id_conversacion,
        **campos,
    )

    if conversacion is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversación no encontrada",
        )

    return conversacion