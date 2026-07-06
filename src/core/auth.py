from fastapi.security import OAuth2PasswordBearer
from fastapi import HTTPException, status, Depends, WebSocket, WebSocketException
from typing import Annotated
from sqlmodel import Session
from dependecies.dependecia import UsuarioServiceDep
from services.usuario_service import UsuarioService
from core.security import verificar_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

TokenDep = Annotated[str, Depends(oauth2_scheme)]

def get_current_user(token: TokenDep, service: UsuarioServiceDep):
    try:
        nombre_usuario = verificar_token(token)

        return service.obtener_usuario_por_nombre(nombre_usuario)

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="No autorizado",
        ) from exc
    
async def get_current_user_ws(websocket: WebSocket, session: Session):
    token = websocket.query_params.get("token")

    if not token:
        raise WebSocketException(code=1008)

    try:
        nombre_usuario = verificar_token(token)
        usuario_service = UsuarioService(session)
        return usuario_service.obtener_usuario_por_nombre(nombre_usuario)

    except ValueError as exc:
        raise WebSocketException(code=1008) from exc