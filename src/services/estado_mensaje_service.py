from database.models import EstadoMensaje
from repositories.estado_mensaje_repository import EstadoMensajeRepository

class EstadoMensajeService:
    def __init__(self, session):
        self.estado_mensaje_repository = EstadoMensajeRepository(session)

    def crear_estado_mensaje(self, estado_mensaje_crear):
        nuevo_estado_mensaje = EstadoMensaje(**estado_mensaje_crear.model_dump())
        return self.estado_mensaje_repository.crear_estado_mensaje(nuevo_estado_mensaje)

    def obtener_todos_estados_mensajes(self):
        return self.estado_mensaje_repository.obtener_todos_estados_mensajes()

    def obtener_estado_mensaje_por_id(self, id: int):
        return self.estado_mensaje_repository.obtener_estado_mensaje_por_id(id)

    def obtener_estado_mensaje_por_nombre(self, nombre: str):
        return self.estado_mensaje_repository.obtener_estado_mensaje_por_nombre(nombre)

    def obtener_mensajes_por_estado_id(self, estado_id: int):
        return self.estado_mensaje_repository.obtener_mensajes_por_estado_id(estado_id)

    def actualizar_estado_mensaje(self, estado_mensaje_id, estado_mensaje_actualizar):
        estado_mensaje_encontrado = (
            self.estado_mensaje_repository.obtener_estado_mensaje_por_id(
                estado_mensaje_id
            )
        )
        if not estado_mensaje_encontrado:
            raise ValueError("Estado de mensaje no encontrado")

        estado_mensaje_encontrado.sqlmodel_update(
            estado_mensaje_actualizar.model_dump(exclude_unset=True)
        )

        return self.estado_mensaje_repository.actualizar_estado_mensaje(
            estado_mensaje_encontrado
        )

    def eliminar_estado_mensaje(self, estado_mensaje_id):
        estado_mensaje_encontrado = (
            self.estado_mensaje_repository.obtener_estado_mensaje_por_id(
                estado_mensaje_id
            )
        )
        if not estado_mensaje_encontrado:
            raise ValueError("Estado de mensaje no encontrado")
        return self.estado_mensaje_repository.eliminar_estado_mensaje(
            estado_mensaje_encontrado
        )
