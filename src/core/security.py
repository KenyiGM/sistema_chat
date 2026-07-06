from pwdlib import PasswordHash
from jose import jwt
from datetime import datetime, timedelta, UTC
from core.config import settings


pwd_context = PasswordHash.recommended()


def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(password: str, hashed: str):
    return pwd_context.verify(password, hashed)


def create_access_token(data: dict):
    payload = data.copy()

    payload["exp"] = datetime.now(UTC) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    encoded_jwt = jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

    return encoded_jwt

def decode_token(token: str):
    return jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])

def verificar_token(token: str):
    try:
        payload = decode_token(token)
        nombre = payload.get("sub")
        if not nombre:
            raise ValueError("Token inválido")
        return nombre
    except ValueError as exc:
        raise exc
    
