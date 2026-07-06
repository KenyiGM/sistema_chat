from fastapi import APIRouter, HTTPException, Depends
from schemas.chat_schema import ChatCrear, ChatActualizar, ChatLectura
from dependecies.dependecia import ChatServiceDep
from core.auth import get_current_user
from typing import Annotated
from schemas.usuario_schema import UsuarioLectura

chat_route = APIRouter(prefix="/chat", tags=["chat"])

@chat_route.post("/", response_model=ChatLectura)
def crear_chat(service: ChatServiceDep, chat_crear: ChatCrear, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.crear_chat(chat_crear)


@chat_route.get("/", response_model=list[ChatLectura])
def obtener_todos_chats(service: ChatServiceDep, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_todos_chats()


@chat_route.get("/{id}", response_model=ChatLectura)
def obtener_chat_por_id(service: ChatServiceDep, id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_chat_por_id(id)


@chat_route.get("/{nombre}", response_model=ChatLectura)
def obtener_chat_por_nombre(service: ChatServiceDep, nombre: str, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_chat_por_nombre(nombre)

@chat_route.get("/usuario/me", response_model=list[ChatLectura])
def obtener_chats_por_usuario_actual(service: ChatServiceDep, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_chats_por_usuario_actual(user_current.id)

@chat_route.get("/usuario/{usuario_id}", response_model=list[ChatLectura])
def obtener_chats_por_usuario_id(service: ChatServiceDep, usuario_id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_chats_por_usuario_id(usuario_id)


@chat_route.get("/tipo/{tipo_id}", response_model=list[ChatLectura])
def obtener_chats_por_tipo_id(service: ChatServiceDep, tipo_id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_chats_por_tipo_id(tipo_id)


@chat_route.get("/estado/{estado_id}", response_model=list[ChatLectura])
def obtener_chats_por_estado_id(service: ChatServiceDep, estado_id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_chats_por_estado_id(estado_id)


@chat_route.put("/{id}", response_model=ChatLectura)
def actualizar_chat(service: ChatServiceDep, id: int, chat: ChatActualizar, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.actualizar_chat(id, chat)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

