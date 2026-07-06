from services.websocket_service import WebSocketService
from services.participante_chat_service import ParticipanteChatService
from services.tipo_chat_service import TipoChatService
from services.estado_mensaje_service import EstadoMensajeService
from services.usuario_service import UsuarioService
from services.mensaje_service import MensajeService
from services.auth_service import AuthService
from fastapi.param_functions import Depends
from sqlmodel import Session
from typing import Annotated

from database import get_session
from services.chat_service import ChatService


SessionDep = Annotated[Session, Depends(get_session)]


# chat
def get_chat_service(session: SessionDep) -> ChatService:
    return ChatService(session)


ChatServiceDep = Annotated[ChatService, Depends(get_chat_service)]


# auth
def get_auth_service(session: SessionDep) -> AuthService:
    return AuthService(session)


AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]


# mensaje
def get_mensaje_service(session: SessionDep) -> MensajeService:
    return MensajeService(session)


MensajeServiceDep = Annotated[MensajeService, Depends(get_mensaje_service)]


# usuario
def get_usuario_service(session: SessionDep) -> UsuarioService:
    return UsuarioService(session)


UsuarioServiceDep = Annotated[UsuarioService, Depends(get_usuario_service)]


# tipo_chat
def get_tipo_chat_service(session: SessionDep) -> TipoChatService:
    return TipoChatService(session)


TipoChatServiceDep = Annotated[TipoChatService, Depends(get_tipo_chat_service)]


# estado_mensaje
def get_estado_mensaje_service(session: SessionDep) -> EstadoMensajeService:
    return EstadoMensajeService(session)


EstadoMensajeServiceDep = Annotated[EstadoMensajeService, Depends(get_estado_mensaje_service)]

#participante_chat
def get_participante_chat_service(session: SessionDep) -> ParticipanteChatService:
    return ParticipanteChatService(session)


ParticipanteChatServiceDep = Annotated[ParticipanteChatService, Depends(get_participante_chat_service)]


#websocket
def get_websocket_service(session: SessionDep) -> WebSocketService:
    return WebSocketService(session)


WebSocketServiceDep = Annotated[WebSocketService, Depends(get_websocket_service)]