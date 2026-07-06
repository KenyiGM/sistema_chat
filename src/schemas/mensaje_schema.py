from datetime import datetime
from pydantic import BaseModel, ConfigDict
from schemas.estado_mensaje_schema import EstadoMensajeLectura
from schemas.chat_schema import ChatLectura
from schemas.usuario_schema import UsuarioLectura


class MensajeBase(BaseModel):
    contenido: str
    emisor_id: int
    chat_id: int

class MensajeCrear(MensajeBase):
    pass

class MensajeActualizar(BaseModel):
    contenido: str | None
    emisor_id: int | None
    chat_id: int | None

class MensajeLectura(MensajeBase):
    id: int
    creado_en: datetime
    estado: EstadoMensajeLectura
    emisor: UsuarioLectura
    chat: ChatLectura

    model_config = ConfigDict(from_attributes=True)