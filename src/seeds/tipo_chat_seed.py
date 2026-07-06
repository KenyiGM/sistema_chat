from sqlmodel import Session, select

from database.databases import engine
from database.models import TipoChat
from utils.enums import TipoChatEnum

def seed_tipos_chat():
    with Session(engine) as session:

        for tipo in TipoChatEnum:
            existente = session.exec(
                select(TipoChat).where(TipoChat.id == tipo.value)
            ).first()
            if existente:
                continue

            session.add(TipoChat(nombre=tipo.name))

        session.commit()