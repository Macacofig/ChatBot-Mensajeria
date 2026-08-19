from pydantic import BaseModel


class FuenteRegistrarUsuario(BaseModel):
    nombre: str
    tipo: str
    es_usuario_nuevo: bool


class FuenteResponse(BaseModel):
    id: int
    nombre: str
    tipo: str
    cantidad_usuarios: int
    cantidad_usuarios_nuevos: int

    model_config = {
        "from_attributes": True
    }