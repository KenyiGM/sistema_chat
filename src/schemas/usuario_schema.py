from typing import Any
from pydantic import ConfigDict, BaseModel


class UsuarioBase(BaseModel):
    nombre: str
    password: str


class UsuarioCrear(UsuarioBase):
    pass


class UsuarioActualizar(UsuarioBase):
    pass


class UsuarioLectura(BaseModel):
    id: int
    nombre: str
    online: bool
    chats_participante: list[Any]
    mensajes: list[Any]

    model_config = ConfigDict(from_attributes=True)
