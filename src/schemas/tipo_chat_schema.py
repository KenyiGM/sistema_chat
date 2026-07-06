from pydantic import BaseModel, ConfigDict

from schemas.chat_schema import ChatLectura


class TipoChatBase(BaseModel):
    nombre: str


class TipoChatCrear(TipoChatBase):
    pass


class TipoChatActualizar(TipoChatBase):
    pass


class TipoChatLectura(TipoChatBase):
    id: int
    chats: list[ChatLectura]

    model_config = ConfigDict(from_attributes=True)
