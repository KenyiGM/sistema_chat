import sys
import pathlib

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import SQLModel, Session, create_engine

ROOT_DIR = pathlib.Path(__file__).resolve().parents[1]
SRC_DIR = ROOT_DIR / "src"
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from database import get_session
from main import app

# Importar los modelos para registrar las tablas en SQLModel.metadata.
from database.models import Chat, Mensaje, ParticipanteChat, TipoChat, Usuario, EstadoMensaje  # noqa: F401

@pytest.fixture
def test_engine():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    yield engine
    SQLModel.metadata.drop_all(engine)

@pytest.fixture
def test_session(test_engine):
    with Session(test_engine) as session:
        yield session

@pytest.fixture
def client(test_engine, monkeypatch):
    def override_get_session():
        with Session(test_engine) as session:
            yield session

    app.dependency_overrides[get_session] = override_get_session
    monkeypatch.setattr("main.create_db_and_tables", lambda: None)
    monkeypatch.setattr("main.seed_tipos_chat", lambda: None)
    monkeypatch.setattr("main.seed_estados_mensaje", lambda: None)
    monkeypatch.setattr("main.seed_usuarios", lambda: None)

    with TestClient(app) as client:
        yield client

    app.dependency_overrides.clear()
