from repositories.usuario_repository import UsuarioRepository
from core.security import create_access_token, verify_password, verificar_token


class AuthService:
    def __init__(self, session):
        self.usuario_repository = UsuarioRepository(session)

    def login(self, usuario):
        usuario_db = self.usuario_repository.obtener_usuario_por_nombre(usuario.nombre)
        if not usuario_db:
            raise ValueError("Usuario o contraseña incorrectos")
        if not verify_password(usuario.password, usuario_db.password_hashed):
            raise ValueError("Usuario o contraseña incorrectos")

        access_token = self.generar_token({"sub": usuario_db.nombre})

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "usuario": usuario_db,
        }

    def generar_token(self, data):
        return create_access_token(data)

    def get_current_user(self, token):
        nombre = verificar_token(token)
        return self.usuario_repository.obtener_usuario_por_nombre(nombre)