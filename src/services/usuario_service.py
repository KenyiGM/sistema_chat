from database.models import Usuario
from repositories.usuario_repository import UsuarioRepository
from core.security import hash_password


class UsuarioService:
    def __init__(self, session):
        self.usuario_repository = UsuarioRepository(session)

    def conectar_usuario(self, usuario_id: int):
        usuario = self.obtener_usuario_por_id(usuario_id)
        if not usuario:
            raise ValueError("Usuario no encontrado")
        if usuario.online == True:
            raise ValueError("Ya está online")
        usuario.online = True
        self.usuario_repository.actualizar_usuario(usuario)

    def desconectar_usuario(self, usuario_id: int):
        usuario = self.obtener_usuario_por_id(usuario_id)
        if not usuario:
            raise ValueError("Usuario no encontrado")
        if usuario.online == False:
            raise ValueError("Ya se desconectó")
        usuario.online = False
        self.usuario_repository.actualizar_usuario(usuario)

    def crear_usuario(self, usuario_crear):
        if self.usuario_repository.obtener_usuario_por_nombre(usuario_crear.nombre):
            raise ValueError("Usuario ya existe")

        nuevo_usuario = Usuario(
            nombre=usuario_crear.nombre,
            password_hashed=hash_password(usuario_crear.password),
            online=False,
        )
        
        return self.usuario_repository.crear_usuario(nuevo_usuario)

    def obtener_todos_usuarios(self):
        return self.usuario_repository.obtener_todos_usuarios()

    def obtener_usuario_por_id(self, id: int):
        return self.usuario_repository.obtener_usuario_por_id(id)

    def obtener_usuario_por_nombre(self, nombre: str):
        return self.usuario_repository.obtener_usuario_por_nombre(nombre)

    def obtener_usuarios_offline(self):

        return self.usuario_repository.obtener_usuarios_offline()

    def obtener_usuarios_online(self):
        return self.usuario_repository.obtener_usuarios_online()

    def actualizar_usuario(self, usuario_id, usuario_actualizar):
        usuario_encontrado = self.usuario_repository.obtener_usuario_por_id(usuario_id)
        if not usuario_encontrado:
            raise ValueError("Usuario no encontrado")

        if usuario_actualizar.password:
            usuario_encontrado.password_hashed = hash_password(
                usuario_actualizar.password
            )

        usuario_encontrado.sqlmodel_update(
            usuario_actualizar.model_dump(exclude_unset=True)
        )

        return self.usuario_repository.actualizar_usuario(usuario_encontrado)

    def eliminar_usuario(self, usuario_id):
        usuario_encontrado = self.usuario_repository.obtener_usuario_por_id(usuario_id)
        if not usuario_encontrado:
            raise ValueError("Usuario no encontrado")
        return self.usuario_repository.eliminar_usuario(usuario_encontrado)
