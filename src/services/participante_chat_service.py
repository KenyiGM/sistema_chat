from database.models import ParticipanteChat
from repositories.participante_chat_repository import ParticipanteChatRepository
from repositories.chat_repository import ChatRepository
from utils.enums import TipoChatEnum

class ParticipanteChatService:
    def __init__(self, session):
        self.participante_chat_repository = ParticipanteChatRepository(session)
        self.chat_repository = ChatRepository(session)

    def crear_participante_chat(self, participante_chat_crear):
        chat = self.chat_repository.obtener_chat_por_id(participante_chat_crear.chat_id)
        if not chat:
            raise ValueError("No existe el chat")

        if self.participante_chat_repository.obtener_participante_chat_por_usuario_id_and_chat_id(
            participante_chat_crear.usuario_id, participante_chat_crear.chat_id
        ):
            raise ValueError("Participante de chat ya existe")


        participantes = self.participante_chat_repository.obtener_participantes_chat_por_chat_id(chat.id)


        if chat.tipo_chat_id == TipoChatEnum.DUO and len(participantes) > 2:
            raise ValueError("Solo pueden participar 2 usuarios")


        nuevo_participante_chat = ParticipanteChat(**participante_chat_crear.model_dump())
        return self.participante_chat_repository.crear_participante_chat(
            nuevo_participante_chat
        )

    def obtener_todos_participantes_chats(self):
        return self.participante_chat_repository.obtener_todos_participantes_chats()

    def obtener_participante_chat_por_id(self, id: int):
        return self.participante_chat_repository.obtener_participante_chat_por_id(id)

    def obtener_participante_chat_por_usuario_id_and_chat_id(
        self, usuario_id: int, chat_id: int
    ):
        return self.participante_chat_repository.obtener_participante_chat_por_usuario_id_and_chat_id(
            usuario_id, chat_id
        )

    def obtener_participantes_chats_por_usuario_id(self, usuario_id: int):
        return self.participante_chat_repository.obtener_participantes_chats_por_usuario_id(
            usuario_id
        )

    def obtener_participantes_chats_por_chat_id(self, chat_id: int):
        return (
            self.participante_chat_repository.obtener_participantes_chats_por_chat_id(
                chat_id
            )
        )

    def actualizar_participante_chat(
        self, participante_chat_id, participante_chat_actualizar
    ):
        participante_chat_encontrado = (
            self.participante_chat_repository.obtener_participante_chat_por_id(
                participante_chat_id
            )
        )
        if not participante_chat_encontrado:
            raise ValueError("Participante de chat no encontrado")

        participante_chat_encontrado.sqlmodel_update(
            participante_chat_actualizar.model_dump(exclude_unset=True)
        )

        return self.participante_chat_repository.actualizar_participante_chat(
            participante_chat_encontrado
        )

    def eliminar_participante_chat(self, participante_chat_id):
        participante_chat_encontrado = (
            self.participante_chat_repository.obtener_participante_chat_por_id(
                participante_chat_id
            )
        )
        if not participante_chat_encontrado:
            raise ValueError("Participante de chat no encontrado")
        return self.participante_chat_repository.eliminar_participante_chat(
            participante_chat_encontrado
        )
