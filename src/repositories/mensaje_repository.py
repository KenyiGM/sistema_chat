from sqlmodel import Session, select
from database.models import Mensaje


class MensajeRepository:
    def __init__(self, session: Session):
        self.session = session

    def crear_mensaje(self, mensaje: Mensaje):
        self.session.add(mensaje)
        self.session.commit()
        self.session.refresh(mensaje)
        return mensaje

    def obtener_todos_mensajes(self):
        return self.session.exec(select(Mensaje)).all()

    def obtener_mensaje_por_id(self, id: int):
        return self.session.get(Mensaje, id)

    def obtener_mensajes_por_chat_id(self, chat_id: int):
        return self.session.exec(
            select(Mensaje).where(Mensaje.chat_id == chat_id)
        ).all()

    def obtener_mensajes_por_emisor_id(self, emisor_id: int):
        return self.session.exec(
            select(Mensaje).where(Mensaje.emisor_id == emisor_id)
        ).all()

    def obtener_mensajes_por_estado_id(self, estado_id: int):
        return self.session.exec(
            select(Mensaje).where(Mensaje.estado_id == estado_id)
        ).all()

    def obtener_mensaje_por_emisor_id_y_mensaje_id(self, emisor_id: int, mensaje_id: int):
        return self.session.exec(
            select(Mensaje).where(
                Mensaje.emisor_id == emisor_id,
                Mensaje.id == mensaje_id,
            )
        ).first()

    def actualizar_mensaje(self, mensaje: Mensaje):
        self.session.add(mensaje)
        self.session.commit()
        self.session.refresh(mensaje)
        return mensaje

    def eliminar_mensaje(self, mensaje: Mensaje):
        self.session.delete(mensaje)
        self.session.commit()
        return mensaje
