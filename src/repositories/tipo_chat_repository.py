from sqlmodel import Session, select
from database.models import TipoChat


class TipoChatRepository:
    def __init__(self, session: Session):
        self.session = session

    def crear_tipo_chat(self, tipo_chat: TipoChat):
        self.session.add(tipo_chat)
        self.session.commit()
        self.session.refresh(tipo_chat)
        return tipo_chat

    def obtener_todos_tipos_chats(self):
        return self.session.exec(select(TipoChat)).all()

    def obtener_tipo_chat_por_id(self, id: int):
        return self.session.get(TipoChat, id)

    def obtener_tipo_chat_por_nombre(self, nombre: str):
        return self.session.exec(select(TipoChat).where(TipoChat.nombre == nombre)).first()

    def actualizar_tipo_chat(self, tipo_chat: TipoChat):
        self.session.add(tipo_chat)
        self.session.commit()
        self.session.refresh(tipo_chat)
        return tipo_chat

    def eliminar_tipo_chat(self, tipo_chat: TipoChat):
        self.session.delete(tipo_chat)
        self.session.commit()
        return tipo_chat
