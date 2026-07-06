from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from core.auth import get_current_user
from schemas.usuario_schema import UsuarioCrear, UsuarioActualizar, UsuarioLectura
from dependecies.dependecia import UsuarioServiceDep

usuario_route = APIRouter(prefix="/usuario", tags=["usuario"])


@usuario_route.post("/", response_model=UsuarioLectura, status_code=201)
def crear_usuario(service: UsuarioServiceDep, usuario: UsuarioCrear, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.crear_usuario(usuario)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@usuario_route.get("/", response_model=list[UsuarioLectura])
def obtener_todos_usuarios(service: UsuarioServiceDep, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_todos_usuarios()


@usuario_route.get("/{id}", response_model=UsuarioLectura)
def obtener_usuario_por_id(service: UsuarioServiceDep, id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_usuario_por_id(id)


@usuario_route.get("/{nombre}", response_model=UsuarioLectura)
def obtener_usuario_por_nombre(service: UsuarioServiceDep, nombre: str, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_usuario_por_nombre(nombre)


@usuario_route.get("/offline", response_model=list[UsuarioLectura])
def obtener_usuarios_offline(service: UsuarioServiceDep, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_usuarios_offline()


@usuario_route.get("/online", response_model=list[UsuarioLectura])
def obtener_usuarios_online(service: UsuarioServiceDep, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    return service.obtener_usuarios_online()


@usuario_route.put("/{id}", response_model=UsuarioLectura)
def actualizar_usuario(service: UsuarioServiceDep, id: int, usuario: UsuarioActualizar, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.actualizar_usuario(id, usuario)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@usuario_route.delete("/{id}", response_model=UsuarioLectura)
def eliminar_usuario(service: UsuarioServiceDep, id: int, user_current: Annotated[UsuarioLectura, Depends(get_current_user)]):
    try:
        return service.eliminar_usuario(id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
