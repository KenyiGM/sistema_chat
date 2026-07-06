from sqlmodel import Session, select

from core.security import hash_password
from database.databases import engine
from database.models import ParticipanteChat, Usuario, Chat


def seed_usuarios():

    with Session(engine) as session:
        usuarios_base = [
            {"nombre": "admin", "password": "admin123"},
            {"nombre": "demo", "password": "demo123"},
            {"nombre": "prueba", "password": "prueba123"}
        ]

        for data in usuarios_base:
            existente = session.exec(
                select(Usuario).where(Usuario.nombre == data["nombre"])
            ).first()
            if existente:
                continue

            usuario = Usuario(
                nombre=data["nombre"],
                password_hashed=hash_password(data["password"]),
            )
            session.add(usuario)

        session.commit()

        chat_base = [
            {"nombre": "CHAT DE PRUEBA DUO", "tipo_chat_id": 1},
            {"nombre": "CHAT DE PRUEBA GRUPAL", "tipo_chat_id": 2}
        ]

        for data in chat_base:
            existente = session.exec(
                select(Chat).where(Chat.nombre == data["nombre"])
            ).first()
            
            if existente:
                continue

            chat = Chat(
                nombre=data["nombre"],
                tipo_chat_id=data["tipo_chat_id"]
            )

            session.add(chat)
        
        session.commit()

        participantes_chat_base = [
            # participantes del chat duo
            {"usuario_id": 1, "chat_id": 1},
            {"usuario_id": 2, "chat_id": 1},
            # participantes del chat grupal
            {"usuario_id": 1, "chat_id": 2},
            {"usuario_id": 2, "chat_id": 2},
            {"usuario_id": 3, "chat_id": 2},
        ]

        for data in participantes_chat_base:
            existente = session.exec(
                select(ParticipanteChat)
                .where(ParticipanteChat.chat_id == data["chat_id"])
                .where(ParticipanteChat.usuario_id == data["usuario_id"])
            ).first()
            
            if existente:
                continue

            participante_chat = ParticipanteChat(
                usuario_id=data["usuario_id"],
                chat_id=data["chat_id"]
            )
            session.add(participante_chat)
        
        session.commit()