from pydantic import BaseModel


class MedicoCrear(BaseModel):
    nombre: str
    telefono: str
    horario: str
    esta_disponible: bool = True


class MedicoResponse(BaseModel):
    id: int
    nombre: str
    telefono: str
    horario: str
    esta_disponible: bool

    model_config = {
        "from_attributes": True
    }