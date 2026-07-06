from sqlmodel import Session, select
from database.models import ParticipanteChat


class ParticipanteChatRepository:
    def __init__(self, session: Session):
        self.session = session

    def crear_participante_chat(self, participante_chat: ParticipanteChat):
        self.session.add(participante_chat)
        self.session.commit()
        self.session.refresh(participante_chat)
        return participante_chat

    def obtener_todos_participantes_chats(self):
        return self.session.exec(select(ParticipanteChat)).all()

    def obtener_participante_chat_por_id(self, id: int):
        return self.session.get(ParticipanteChat, id)

    def obtener_participante_chat_por_usuario_id(self, usuario_id: int):
        return self.session.exec(
            select(ParticipanteChat).where(ParticipanteChat.usuario_id == usuario_id)
        ).all()

    def obtener_participantes_chat_por_chat_id(self, chat_id: int):
        return self.session.exec(
            select(ParticipanteChat).where(ParticipanteChat.chat_id == chat_id)
        ).all()

    def obtener_participante_chat_por_usuario_id_and_chat_id(
        self, usuario_id: int, chat_id: int
    ):
        return self.session.exec(
            select(ParticipanteChat).where(
                ParticipanteChat.usuario_id == usuario_id,
                ParticipanteChat.chat_id == chat_id,
            )
        ).first()

    def actualizar_participante_chat(self, participante_chat: ParticipanteChat):
        self.session.add(participante_chat)
        self.session.commit()
        self.session.refresh(participante_chat)
        return participante_chat

    def eliminar_participante_chat(self, participante_chat: ParticipanteChat):
        self.session.delete(participante_chat)
        self.session.commit()
        return participante_chat
