from pydantic import BaseModel, ConfigDict

class ChatBase(BaseModel):
    nombre: str
    activo: bool
    tipo_chat_id: int

class ChatCrear(ChatBase):
    pass

class ChatActualizar(ChatBase):
    pass

class ChatLectura(ChatBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
