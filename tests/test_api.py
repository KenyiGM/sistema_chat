import pytest


def test_crear_usuario_api(client):
    response = client.post(
        "/usuario/",
        json={"nombre": "apiuser", "password": "secret"},
    )

    assert response.status_code == 201
    data = response.json()
    assert data["nombre"] == "apiuser"
    assert data["online"] is False
    assert "id" in data


def test_obtener_usuarios_api(client):
    client.post(
        "/usuario/",
        json={"nombre": "apiuser2", "password": "secret"},
    )

    response = client.get("/usuario/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert any(user["nombre"] == "apiuser2" for user in data)


def test_login_api(client):
    client.post(
        "/usuario/",
        json={"nombre": "loginuser", "password": "secret"},
    )

    response = client.post(
        "/auth/login",
        json={"nombre": "loginuser", "password": "secret"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["token_type"] == "bearer"
    assert data["access_token"]
    assert data["usuario"]["nombre"] == "loginuser"


def test_login_api_fails_with_wrong_password(client):
    client.post(
        "/usuario/",
        json={"nombre": "loginuser2", "password": "secret"},
    )

    response = client.post(
        "/auth/login",
        json={"nombre": "loginuser2", "password": "wrong"},
    )

    assert response.status_code == 401
