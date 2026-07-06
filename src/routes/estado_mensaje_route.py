from fastapi import APIRouter, HTTPException, Depends
from schemas.estado_mensaje_schema import EstadoMensajeCrear, EstadoMensajeActualizar, EstadoMensajeLectura
from dependecies.dependecia import EstadoMensajeServiceDep
from typing import Annotated
from schemas.usuario_schema import UsuarioLectura
from core.auth import get_current_user

estado_mensaje_route = APIRouter(prefix="/estado_mensaje", tags=["estado_mensaje"])

@estado_mensaje_route.post("/", response_model=EstadoMensajeLectura, status_code=201)
def crear_estado_mensaje(service: EstadoMensajeServiceDep, estado_mensaje: EstadoMensajeCrear, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.crear_estado_mensaje(estado_mensaje)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
@estado_mensaje_route.get("/", response_model=list[EstadoMensajeLectura])
def obtener_todos_estados_mensajes(service: EstadoMensajeServiceDep, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_todos_estados_mensajes()

@estado_mensaje_route.get("/{id}", response_model=EstadoMensajeLectura)
def obtener_estado_mensaje_por_id(service: EstadoMensajeServiceDep, id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_estado_mensaje_por_id(id)

@estado_mensaje_route.get("/{nombre}", response_model=EstadoMensajeLectura)
def obtener_estado_mensaje_por_nombre(service: EstadoMensajeServiceDep, nombre: str, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_estado_mensaje_por_nombre(nombre)

@estado_mensaje_route.put("/{id}", response_model=EstadoMensajeLectura)
def actualizar_estado_mensaje(service: EstadoMensajeServiceDep, id: int, estado_mensaje: EstadoMensajeActualizar, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.actualizar_estado_mensaje(id, estado_mensaje)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@estado_mensaje_route.delete("/{id}", response_model=EstadoMensajeLectura)
def eliminar_estado_mensaje(service: EstadoMensajeServiceDep, id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.eliminar_estado_mensaje(id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))