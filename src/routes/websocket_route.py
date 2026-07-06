from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from sqlmodel import Session

from services.websocket_service import WebSocketService
from core.auth import get_current_user_ws
from database import get_session

websocket_router = APIRouter(prefix="/ws", tags=["WebSocket"])


@websocket_router.websocket("/{chat_id}")
async def websocket_chat(
    websocket: WebSocket,
    chat_id: int,
    session: Session = Depends(get_session),
):
    current_user = await get_current_user_ws(websocket, session)
    usuario_id = current_user.id
    try:
        svc = WebSocketService(session)

        await svc.conectar(
            websocket,
            usuario_id,
            chat_id,
        )
        while True:
            evento = await websocket.receive_json()

            await svc.procesar_evento(
                usuario_id,
                chat_id,
                evento,
            )
    except WebSocketDisconnect:
        await svc.desconectar(
            websocket,
            usuario_id,
            chat_id,
        )
    except ValueError as ex:
        await websocket.send_json({"error": str(ex)})
