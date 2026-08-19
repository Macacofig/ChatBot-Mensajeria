from pydantic import BaseModel


class MedicoTratamientoCrear(BaseModel):
    id_medico: int
    id_tratamiento: int


class MedicoTratamientoResponse(BaseModel):
    id: int
    id_medico: int
    id_tratamiento: int

    model_config = {
        "from_attributes": True
    }


class MedicoResponse(BaseModel):
    id: int
    nombre: str
    telefono: str
    horario: str
    esta_disponible: bool

    model_config = {
        "from_attributes": True
    }