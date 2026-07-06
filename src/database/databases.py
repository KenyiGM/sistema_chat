from sqlmodel import create_engine, Session, SQLModel
from contextlib import contextmanager
from core.config import settings

engine = create_engine(f"{settings.DATABASE_URL}")

def get_session():
    with Session(engine) as session:
        yield session


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
