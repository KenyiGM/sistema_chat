from contextlib import asynccontextmanager

from routes.auth_route import auth_route
from routes.chat_route import chat_route
from routes.estado_mensaje_route import estado_mensaje_route
from routes.mensaje_route import mensaje_route
from routes.participante_chat_route import participante_chat_route
from routes.tipo_chat_route import tipo_chat_route
from routes.usuario_route import usuario_route
from routes.websocket_route import websocket_router


from fastapi import FastAPI
from database.databases import create_db_and_tables
from core.config import settings
from seeds.core_prueba_seed import seed_usuarios
from seeds.estado_mensaje_seed import seed_estados_mensaje
from seeds.tipo_chat_seed import seed_tipos_chat


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    seed_tipos_chat()
    seed_estados_mensaje()
    seed_usuarios()
    yield


app = FastAPI(title=settings.APP_NAME, lifespan=lifespan)



app.include_router(auth_route)
app.include_router(chat_route)
app.include_router(estado_mensaje_route)
app.include_router(mensaje_route)
app.include_router(participante_chat_route)
app.include_router(tipo_chat_route)
app.include_router(usuario_route)
app.include_router(websocket_router)
