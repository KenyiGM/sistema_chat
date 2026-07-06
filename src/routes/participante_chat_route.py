from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from core.auth import get_current_user
from schemas.participante_chat_schema import ParticipanteChatCrear, ParticipanteChatActualizar, ParticipanteChatLectura
from dependecies.dependecia import ParticipanteChatServiceDep
from schemas.usuario_schema import UsuarioLectura

participante_chat_route = APIRouter(prefix="/participante_chat", tags=["participante_chat"])

@participante_chat_route.post("/", response_model=ParticipanteChatLectura, status_code=201)
def crear_participante_chat(service: ParticipanteChatServiceDep, participante_chat: ParticipanteChatCrear, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.crear_participante_chat(participante_chat)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@participante_chat_route.get("/", response_model=list[ParticipanteChatLectura])
def obtener_todos_participantes_chat(service: ParticipanteChatServiceDep, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_todos_participantes_chat()

@participante_chat_route.get("/{id}", response_model=ParticipanteChatLectura)
def obtener_participante_chat_por_id(service: ParticipanteChatServiceDep, id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_participante_chat_por_id(id)

@participante_chat_route.get("/usuario/{usuario_id}", response_model=list[ParticipanteChatLectura])
def obtener_participante_chat_por_usuario_id(service: ParticipanteChatServiceDep, usuario_id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_participantes_chats_por_usuario_id(usuario_id)

@participante_chat_route.get("/chat/{chat_id}", response_model=list[ParticipanteChatLectura])
def obtener_participante_chat_por_chat_id(service: ParticipanteChatServiceDep, chat_id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_participantes_chats_por_chat_id(chat_id)

@participante_chat_route.put("/{id}", response_model=ParticipanteChatLectura)
def actualizar_participante_chat(service: ParticipanteChatServiceDep, id: int, participante_chat: ParticipanteChatActualizar, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.actualizar_participante_chat(id, participante_chat)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@participante_chat_route.delete("/{id}", response_model=ParticipanteChatLectura)
def eliminar_participante_chat(service: ParticipanteChatServiceDep, id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.eliminar_participante_chat(id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
