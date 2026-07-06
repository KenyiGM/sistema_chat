from pydantic import BaseModel, ConfigDict


class ParticipanteChatBase(BaseModel):
    usuario_id: int
    chat_id: int
    admin: bool


class ParticipanteChatCrear(ParticipanteChatBase):
    pass


class ParticipanteChatActualizar(ParticipanteChatBase):
    pass


class ParticipanteChatLectura(ParticipanteChatBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
