from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from core.auth import get_current_user
from schemas.tipo_chat_schema import TipoChatCrear, TipoChatActualizar, TipoChatLectura
from dependecies.dependecia import TipoChatServiceDep
from schemas.usuario_schema import UsuarioLectura

tipo_chat_route = APIRouter(prefix="/tipo_chat", tags=["tipo_chat"])

@tipo_chat_route.post("/", response_model=TipoChatLectura)
def crear_tipo_chat(service: TipoChatServiceDep, tipo_chat: TipoChatCrear, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.crear_tipo_chat(tipo_chat)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@tipo_chat_route.get("/", response_model=list[TipoChatLectura])
def obtener_todos_tipos_chats(service: TipoChatServiceDep, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_todos_tipos_chats()

@tipo_chat_route.get("/{id}", response_model=TipoChatLectura)
def obtener_tipo_chat_por_id(service: TipoChatServiceDep, id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_tipo_chat_por_id(id)

@tipo_chat_route.put("/{id}", response_model=TipoChatLectura)
def actualizar_tipo_chat(service: TipoChatServiceDep, id: int, tipo_chat: TipoChatActualizar, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.actualizar_tipo_chat(id, tipo_chat)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@tipo_chat_route.delete("/{id}", response_model=TipoChatLectura)
def eliminar_tipo_chat(service: TipoChatServiceDep, id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.eliminar_tipo_chat(id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
