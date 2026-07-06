from database.models import TipoChat
from repositories.tipo_chat_repository import TipoChatRepository


class TipoChatService:
    def __init__(self, session):
        self.tipo_chat_repository = TipoChatRepository(session)

    def crear_tipo_chat(self, tipo_chat_crear):
        if self.tipo_chat_repository.obtener_tipo_chat_por_nombre(
            tipo_chat_crear.nombre
        ):
            raise ValueError("Tipo de chat ya existe")

        nuevo_tipo_chat = TipoChat(**tipo_chat_crear.model_dump())
        return self.tipo_chat_repository.crear_tipo_chat(nuevo_tipo_chat)

    def obtener_todos_tipos_chats(self):
        return self.tipo_chat_repository.obtener_todos_tipos_chats()

    def obtener_tipo_chat_por_id(self, id: int):
        return self.tipo_chat_repository.obtener_tipo_chat_por_id(id)

    def obtener_tipo_chat_por_nombre(self, nombre: str):
        return self.tipo_chat_repository.obtener_tipo_chat_por_nombre(nombre)

    def actualizar_tipo_chat(self, tipo_chat_id, tipo_chat_actualizar):
        tipo_chat_encontrado = self.tipo_chat_repository.obtener_tipo_chat_por_id(
            tipo_chat_id
        )
        if not tipo_chat_encontrado:
            raise ValueError("Tipo de chat no encontrado")

        tipo_chat_encontrado.sqlmodel_update(
            tipo_chat_actualizar.model_dump(exclude_unset=True)
        )

        return self.tipo_chat_repository.actualizar_tipo_chat(tipo_chat_encontrado)

    def eliminar_tipo_chat(self, tipo_chat_id):
        tipo_chat_encontrado = self.tipo_chat_repository.obtener_tipo_chat_por_id(
            tipo_chat_id
        )
        if not tipo_chat_encontrado:
            raise ValueError("Tipo de chat no encontrado")
        return self.tipo_chat_repository.eliminar_tipo_chat(tipo_chat_encontrado)
