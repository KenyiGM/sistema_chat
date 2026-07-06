from sqlmodel import Session, select
from database.models import Chat


class ChatRepository:
    def __init__(self, session: Session):
        self.session = session

    def crear_chat(self, chat: Chat):
        self.session.add(chat)
        self.session.commit()
        self.session.refresh(chat)
        return chat

    def obtener_todos_chats(self):
        return self.session.exec(select(Chat)).all()

    def obtener_chat_por_id(self, id: int):
        return self.session.get(Chat, id)

    def actualizar_chat(self, chat: Chat):
        self.session.add(chat)
        self.session.commit()
        self.session.refresh(chat)
        return chat

    def eliminar_chat(self, chat: Chat):
        self.session.delete(chat)
        self.session.commit()
        return chat
