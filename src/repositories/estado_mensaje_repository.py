from sqlmodel import Session, select
from database.models import EstadoMensaje


class EstadoMensajeRepository:
    def __init__(self, session: Session):
        self.session = session

    def crear_estado_mensaje(self, estado_mensaje: EstadoMensaje):
        self.session.add(estado_mensaje)
        self.session.commit()
        self.session.refresh(estado_mensaje)
        return estado_mensaje

    def obtener_todos_estados_mensajes(self):
        return self.session.exec(select(EstadoMensaje)).all()

    def obtener_estado_mensaje_por_id(self, id: int):
        return self.session.get(EstadoMensaje, id)

    def obtener_estado_mensaje_por_nombre(self, nombre: str):
        return self.session.exec(
            select(EstadoMensaje).where(EstadoMensaje.nombre == nombre)
        ).first()

    def actualizar_estado_mensaje(self, estado_mensaje: EstadoMensaje):
        self.session.add(estado_mensaje)
        self.session.commit()
        self.session.refresh(estado_mensaje)
        return estado_mensaje

    def eliminar_estado_mensaje(self, estado_mensaje: EstadoMensaje):
        self.session.delete(estado_mensaje)
        self.session.commit()
        return estado_mensaje
