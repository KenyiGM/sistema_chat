from enum import Enum


class EstadoMensajeEnum(Enum):
    PENDIENTE = 1
    ENVIADO = 2
    RECIBIDO = 3
    LEIDO = 4
    ELIMINADO_PARA_TI = 5
    ELIMINADO_PARA_TODOS = 6
    EDITADO = 7


class TipoChatEnum(Enum):
    DUO = 1
    GRUPAL = 2
