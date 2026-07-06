from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from core.auth import get_current_user
from schemas.mensaje_schema import MensajeActualizar, MensajeLectura
from dependecies.dependecia import MensajeServiceDep
from schemas.usuario_schema import UsuarioLectura

mensaje_route = APIRouter(prefix="/mensaje", tags=["mensaje"])


@mensaje_route.get("/", response_model=list[MensajeLectura])
def obtener_todos_mensajes(service: MensajeServiceDep, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_todos_mensajes()

@mensaje_route.get("/{id}", response_model=MensajeLectura)
def obtener_mensaje_por_id(service: MensajeServiceDep, id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_mensaje_por_id(id)

@mensaje_route.get("/chat/{chat_id}", response_model=list[MensajeLectura])
def obtener_mensajes_por_chat_id(service: MensajeServiceDep, chat_id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_mensajes_por_chat_id(chat_id)

@mensaje_route.get("/emisor/{emisor_id}", response_model=list[MensajeLectura])
def obtener_mensajes_por_emisor_id(service: MensajeServiceDep, emisor_id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_mensajes_por_emisor_id(emisor_id)

@mensaje_route.get("/estado/{estado_id}", response_model=list[MensajeLectura])
def obtener_mensajes_por_estado_id(service: MensajeServiceDep, estado_id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_mensajes_por_estado_id(estado_id)

@mensaje_route.put("/{id}", response_model=MensajeLectura)
def actualizar_mensaje(service: MensajeServiceDep, id: int, mensaje: MensajeActualizar, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.actualizar_mensaje(id, mensaje)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@mensaje_route.delete("/{id}", response_model=MensajeLectura)
def eliminar_mensaje(service: MensajeServiceDep, id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.eliminar_mensaje(id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))