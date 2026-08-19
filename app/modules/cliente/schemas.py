from pydantic import BaseModel


class ClienteRegistrarUso(BaseModel):
    telefono: str
    id_paciente: int | None = None


class ClienteResponse(BaseModel):
    id: int
    telefono: str
    id_paciente: int | None
    cantidad_usos_app: int
    cantidad_citas: int

    model_config = {
        "from_attributes": True
    }