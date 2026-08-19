from decimal import Decimal

from pydantic import BaseModel


class TratamientoCrear(BaseModel):
    nombre: str
    tipo: str
    costo: Decimal
    descripcion: str | None = None


class TratamientoResponse(BaseModel):
    id: int
    nombre: str
    descripcion: str | None
    tipo: str
    costo: Decimal

    model_config = {
        "from_attributes": True
    }