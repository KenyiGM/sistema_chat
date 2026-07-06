from sqlmodel import Session, select

from database.databases import create_db_and_tables, engine
from database.models import EstadoMensaje
from utils.enums import EstadoMensajeEnum

def seed_estados_mensaje():

    with Session(engine) as session:

        for estado in EstadoMensajeEnum:
            existente = session.exec(
                select(EstadoMensaje).where(EstadoMensaje.id == estado.value)
            ).first()
            if existente:
                continue

            session.add(EstadoMensaje(nombre=estado.name))

        session.commit()
