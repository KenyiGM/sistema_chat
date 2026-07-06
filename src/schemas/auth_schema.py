from pydantic import BaseModel

from .usuario_schema import UsuarioLectura


class TokenSchema(BaseModel):
    access_token: str
    token_type: str
    usuario: UsuarioLectura


class TokenData(BaseModel):
    nombre: str | None = None


class LoginSchema(BaseModel):
    nombre: str
    password: str
