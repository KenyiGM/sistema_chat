from fastapi import WebSocket

from core.websocket import manager
from services.mensaje_service import MensajeService
from services.usuario_service import UsuarioService
from services.participante_chat_service import ParticipanteChatService
from schemas.mensaje_schema import MensajeCrear, MensajeActualizar

class WebSocketService:

    def __init__(self, session):
        self.usuario_service = UsuarioService(session)
        self.participante_chat_service = ParticipanteChatService(session)
        self.mensaje_service = MensajeService(session)
        self.manager = manager

    def _build_payload(self, mensaje, tipo: str):
        return {
            "type": tipo,
            "id": mensaje.id,
            "contenido": mensaje.contenido,
            "chat_id": mensaje.chat_id,
            "emisor_id": mensaje.emisor_id,
            "estado_id": mensaje.estado_id,
            "creado_en": mensaje.creado_en.isoformat() if mensaje.creado_en else None
        }

    async def conectar(self, websocket: WebSocket, usuario_id: int, chat_id: int):

        if not self.participante_chat_service.obtener_participante_chat_por_usuario_id_and_chat_id(
            usuario_id,
            chat_id
        ):
            raise ValueError("El usuario no es participante de este chat")
        
        self.usuario_service.conectar_usuario(usuario_id)

        await self.manager.connect(chat_id, websocket)


    async def desconectar(
        self,
        websocket: WebSocket,
        usuario_id: int,
        chat_id: int,
    ):

        self.usuario_service.desconectar_usuario(usuario_id)

        self.manager.disconnect(chat_id, websocket)


    async def procesar_evento(self, usuario_id: int, chat_id: int, evento: dict):

        tipo = evento.get("type")
        
        if not tipo:
            raise ValueError("Evento inválido")

        match tipo:

            case "send_message":
                try:

                    mensaje = self.mensaje_service.crear_mensaje(
                        MensajeCrear(
                            contenido=evento["contenido"],
                            emisor_id=usuario_id,
                            chat_id=chat_id,
                        )
                    )

                    payload = self._build_payload(mensaje)

                    await self.manager.send_to_chat(mensaje.chat_id, payload)

                except Exception as e:
                    await self.manager.send_to_chat(chat_id, {
                        "type": "error",
                        "message": str(e)
                    })


            case "edit_message":
                
                try:

                    mensaje = self.mensaje_service.actualizar_mensaje(
                        mensaje_id=evento["mensaje_id"],
                        mensaje_actualizar=MensajeActualizar(
                            contenido=evento["contenido"],
                        )
                    )

                    payload = self._build_payload(mensaje)

                    await self.manager.send_to_chat(mensaje.chat_id, payload)
                
                except Exception as e:
                    await self.manager.send_to_chat(chat_id, {
                        "type": "error",
                        "message": str(e)
                    })

            case "delete_message":

                try:
                    mensaje = self.mensaje_service.eliminar_mensaje(
                        usuario_id=usuario_id,
                        mensaje_id=evento["mensaje_id"],
                    )

                    payload = self._build_payload(mensaje)

                    await self.manager.send_to_chat(mensaje.chat_id, payload)
                
                except Exception as e:
                    await self.manager.send_to_chat(chat_id, {
                        "type": "error",
                        "message": str(e)
                    })
            
            case "read_message":
                try:

                    mensaje = self.mensaje_service.marcar_como_leido(
                        usuario_id=usuario_id,
                        mensaje_id=evento["mensaje_id"],
                    )

                    payload = self._build_payload(mensaje)

                    await self.manager.send_to_chat(mensaje.chat_id, payload)
                except Exception as e:
                    await self.manager.send_to_chat(chat_id, {
                        "type": "error",
                        "message": str(e)
                    })

            case _:
                raise ValueError("Evento no soportado.")