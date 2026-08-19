from datetime import date

from pydantic import BaseModel


class PacienteCrear(BaseModel):
    nombre: str
    telefono: str
    fecha_nacimiento: date | None = None


class PacienteResponse(BaseModel):
    id: int
    nombre: str
    telefono: str
    fecha_nacimiento: date | None = None

    model_config = {
        "from_attributes": True
    }