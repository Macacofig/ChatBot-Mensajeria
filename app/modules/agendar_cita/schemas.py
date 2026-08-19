from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AgendarCitaCrear(BaseModel):
    id_tratamiento: int
    id_medico: int
    id_paciente: int
    horario_atencion: str
    estado: str
    fecha_cita: datetime


class AgendarCitaActualizarEstado(BaseModel):
    estado: str


class AgendarCitaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    id_tratamiento: int
    id_medico: int
    id_paciente: int
    horario_atencion: str
    estado: str
    fecha_cita: datetime