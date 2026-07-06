from fastapi import Depends
from fastapi import APIRouter, HTTPException
from schemas.auth_schema import TokenSchema, LoginSchema
from dependecies.dependecia import AuthServiceDep

auth_route = APIRouter(prefix="/auth", tags=["auth"])


@auth_route.post("/login", response_model=TokenSchema)
def login(usuario: LoginSchema, service: AuthServiceDep):
    try:
        return service.login(usuario)
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))

