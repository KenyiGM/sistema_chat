from database.models import Chat
from repositories.chat_repository import ChatRepository

class ChatService:
    def __init__(self, session):
        self.chat_repository = ChatRepository(session)

    def crear_chat(self, chat_crear):
        nuevo_chat = Chat(**chat_crear.model_dump())
        return self.chat_repository.crear_chat(nuevo_chat)

    def obtener_todos_chats(self):
        return self.chat_repository.obtener_todos_chats()

    def obtener_chat_por_id(self, id: int):
        return self.chat_repository.obtener_chat_por_id(id)

    def obtener_chats_por_usuario_id(self, usuario_id: int):
        return self.chat_repository.obtener_chats_por_usuario_id(usuario_id)

    def obtener_chats_por_tipo_id(self, tipo_id: int):
        return self.chat_repository.obtener_chats_por_tipo_id(tipo_id)

    def obtener_chats_por_estado_id(self, estado_id: int):
        return self.chat_repository.obtener_chats_por_estado_id(estado_id)

    def actualizar_chat(self, chat_id, chat_actualizar):
        chat_encontrado = self.chat_repository.obtener_chat_por_id(chat_id)
        if not chat_encontrado:
            raise ValueError("Chat no encontrado")

        chat_encontrado.sqlmodel_update(chat_actualizar.model_dump(exclude_unset=True))

        return self.chat_repository.actualizar_chat(chat_encontrado)

    
