from pydantic import BaseModel, ConfigDict
from database.models import EstadoMensaje

class EstadoMensajeBase(BaseModel):
    nombre: str

class EstadoMensajeCrear(EstadoMensajeBase):
    pass

class EstadoMensajeActualizar(EstadoMensajeBase):
    pass

class EstadoMensajeLectura(EstadoMensajeBase):
    id: int

    model_config = ConfigDict(from_attributes=True)