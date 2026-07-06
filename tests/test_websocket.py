import pytest
from starlette.websockets import WebSocketDisconnect
from core.security import create_access_token, hash_password
from database.models import Usuario, Chat, TipoChat, ParticipanteChat, EstadoMensaje
from utils.enums import TipoChatEnum, EstadoMensajeEnum


def setup_chat_user(test_session):
    tipo_chat = TipoChat(id=TipoChatEnum.DUO.value, nombre=TipoChatEnum.DUO.name)
    test_session.add(tipo_chat)

    estado = EstadoMensaje(id=EstadoMensajeEnum.ENVIADO.value, nombre=EstadoMensajeEnum.ENVIADO.name)
    test_session.add(estado)

    usuario = Usuario(nombre="wsuser", password_hashed=hash_password("secret"), online=False)
    test_session.add(usuario)
    test_session.commit()
    test_session.refresh(usuario)

    chat = Chat(nombre="chat_ws_test", tipo_chat_id=tipo_chat.id)
    test_session.add(chat)
    test_session.commit()
    test_session.refresh(chat)

    participante = ParticipanteChat(usuario_id=usuario.id, chat_id=chat.id)
    test_session.add(participante)
    test_session.commit()

    return usuario, chat


def test_websocket_send_message(client, test_session):
    usuario, chat = setup_chat_user(test_session)
    token = create_access_token({"sub": usuario.nombre})

    with client.websocket_connect(f"/ws/{chat.id}?token={token}") as websocket:
        websocket.send_json({"type": "send_message", "contenido": "hola mundo"})
        mensaje = websocket.receive_json()

    assert mensaje["chat_id"] == chat.id
    assert mensaje["contenido"] == "hola mundo"
    assert mensaje["emisor_id"] == usuario.id


def test_websocket_rejects_missing_token(client):
    try:
        with client.websocket_connect("/ws/1") as websocket:
            assert websocket.close_code == 1008
    except WebSocketDisconnect as exc_info:
        assert exc_info.code == 1008
