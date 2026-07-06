from database.models import Mensaje
from repositories.mensaje_repository import MensajeRepository
from utils.enums import EstadoMensajeEnum


class MensajeService:
    def __init__(self, session):
        self.mensaje_repository = MensajeRepository(session)

    def crear_mensaje(self, mensaje_creado):
        mensaje_data = mensaje_creado.model_dump()
        mensaje_data["estado_id"] = EstadoMensajeEnum.ENVIADO.value
        nuevo_mensaje = Mensaje(**mensaje_data)
        return self.mensaje_repository.crear_mensaje(nuevo_mensaje)

    def obtener_todos_mensajes(self):
        return self.mensaje_repository.obtener_todos_mensajes()

    def obtener_mensaje_por_id(self, id: int):
        return self.mensaje_repository.obtener_mensaje_por_id(id)

    def obtener_mensajes_por_chat_id(self, chat_id: int):
        return self.mensaje_repository.obtener_mensajes_por_chat_id(chat_id)

    def obtener_mensajes_por_emisor_id(self, emisor_id: int):
        return self.mensaje_repository.obtener_mensajes_por_emisor_id(emisor_id)

    def obtener_mensajes_por_estado_id(self, estado_id: int):
        return self.mensaje_repository.obtener_mensajes_por_estado_id(estado_id)

    def actualizar_mensaje(self, mensaje_id, mensaje_actualizar):
        mensaje_encontrado = self.mensaje_repository.obtener_mensaje_por_id(mensaje_id)
        if not mensaje_encontrado:
            raise ValueError("Mensaje no encontrado")

        mensaje_encontrado.estado_id = EstadoMensajeEnum.EDITADO.value

        mensaje_encontrado.sqlmodel_update(
            mensaje_actualizar.model_dump(exclude_unset=True)
        )

        return self.mensaje_repository.actualizar_mensaje(mensaje_encontrado)

    def marcar_como_leido(self, usuario_id, mensaje_id):
        mensaje_encontrado = (
            self.mensaje_repository.obtener_mensaje_por_emisor_id_y_mensaje_id(
                usuario_id, mensaje_id
            )
        )
        if not mensaje_encontrado:
            raise ValueError("Mensaje no encontrado")
        mensaje_encontrado.estado_id = EstadoMensajeEnum.LEIDO.value
        return self.mensaje_repository.actualizar_mensaje(mensaje_encontrado)

    def eliminar_mensaje(self, usuario_id, mensaje_id):
        mensaje_encontrado = self.mensaje_repository.obtener_mensaje_por_id(mensaje_id)
        if not mensaje_encontrado:
            raise ValueError("Mensaje no encontrado")
        return self.mensaje_repository.eliminar_mensaje(mensaje_encontrado)
