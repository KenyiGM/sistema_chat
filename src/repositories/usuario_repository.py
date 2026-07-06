from sqlmodel import Session, select
from database.models import Usuario


class UsuarioRepository:
    def __init__(self, session: Session):
        self.session = session

    def crear_usuario(self, usuario: Usuario):
        self.session.add(usuario)
        self.session.commit()
        self.session.refresh(usuario)
        return usuario

    def obtener_todos_usuarios(self):
        return self.session.exec(select(Usuario)).all()

    def obtener_usuario_por_id(self, id: int):
        return self.session.get(Usuario, id)

    def obtener_usuario_por_nombre(self, nombre: str):
        return self.session.exec(select(Usuario).filter(Usuario.nombre == nombre)).first()

    def obtener_usuarios_offline(self):
        return self.session.exec(select(Usuario).filter(Usuario.online == False)).all()

    def obtener_usuarios_online(self):
        return self.session.exec(select(Usuario).filter(Usuario.online == True)).all()

    def actualizar_usuario(self, usuario: Usuario):
        self.session.add(usuario)
        self.session.commit()
        self.session.refresh(usuario)
        return usuario

    def eliminar_usuario(self, usuario: Usuario):
        self.session.delete(usuario)
        self.session.commit()
        return usuario
