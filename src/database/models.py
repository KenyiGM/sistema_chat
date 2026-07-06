from sqlmodel import Relationship
from datetime import datetime, timezone
from sqlmodel import SQLModel, Field, Column


class Usuario(SQLModel, table=True):
    # pertenece solo al usuario
    id: int = Field(default=None, primary_key=True)
    nombre: str = Field(unique=True, nullable=False)
    password_hashed: str
    online: bool = Field(default=False)

    chats_participante: list["ParticipanteChat"] = Relationship(back_populates="usuario")
    mensajes: list["Mensaje"] = Relationship(back_populates="emisor")

class EstadoMensaje(SQLModel, table=True):
    __tablename__ = "estado_mensaje"
    id: int = Field(default=None, primary_key=True)
    nombre: str = Field(unique=True, nullable=False)

    mensajes: list["Mensaje"] = Relationship(back_populates="estado")


class Mensaje(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    contenido: str = Field(default=None)  # el contenido del mensaje
    estado_id: int = Field(
        default=None, foreign_key="estado_mensaje.id"
    )  # el estado del mensaje
    emisor_id: int = Field(
        default=None, foreign_key="usuario.id"
    )  # el usuario que envia el mensaje
    chat_id: int = Field(
        default=None, foreign_key="chat.id"
    )  # el chat al que pertenece el mensaje
    creado_en: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    editado_en: datetime = Field(default=None, nullable=True, sa_column_kwargs={"onupdate": datetime.now(timezone.utc)})

    estado: "EstadoMensaje" = Relationship(back_populates="mensajes")
    chat: "Chat" = Relationship(back_populates="mensajes")
    emisor: "Usuario" = Relationship(back_populates="mensajes")

class TipoChat(SQLModel, table=True):
    __tablename__ = "tipo_chat"
    id: int = Field(default=None, primary_key=True)
    nombre: str = Field(unique=True, nullable=False)

    chats: list["Chat"] = Relationship(back_populates="tipo")

class Chat(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    nombre: str = Field(unique=True, nullable=False)
    activo: bool = Field(default=True)
    tipo_chat_id: int = Field(default=None, foreign_key="tipo_chat.id")  # tipo de chat

    tipo: "TipoChat" = Relationship(back_populates="chats")

    mensajes: list["Mensaje"] = Relationship(
        back_populates="chat"
    )  # los mensajes del chat
    participantes: list["ParticipanteChat"] = Relationship(
        back_populates="chat"
    )  # los usuarios que participan en el chat


class ParticipanteChat(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    usuario_id: int = Field(default=None, foreign_key="usuario.id")
    chat_id: int = Field(default=None, foreign_key="chat.id")
    admin: bool = Field(default=False)  # saber si el usuario es admin

    usuario: "Usuario" = Relationship(back_populates="chats_participante")
    chat: "Chat" = Relationship(back_populates="participantes")
