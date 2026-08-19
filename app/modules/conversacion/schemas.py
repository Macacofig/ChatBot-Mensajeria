from pydantic import BaseModel, ConfigDict


class ConversacionCrear(BaseModel):
    id_paciente: int
    nombre_persona_atendida: str | None = None
    dolencia: str | None = None
    contexto: str | None = None
    prioridad: str | None = None
    categoria: str | None = None
    motivo_derivacion_humano: str | None = None


class ConversacionActualizar(BaseModel):
    nombre_persona_atendida: str | None = None
    dolencia: str | None = None
    contexto: str | None = None
    prioridad: str | None = None
    categoria: str | None = None
    motivo_derivacion_humano: str | None = None


class ConversacionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    id_paciente: int
    nombre_persona_atendida: str | None
    dolencia: str | None
    contexto: str | None
    prioridad: str | None
    categoria: str | None
    motivo_derivacion_humano: str | None