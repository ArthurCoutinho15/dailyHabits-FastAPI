from fastapi import APIRouter
from api.routes import usuarios, habitos

api_router = APIRouter()
api_router.include_router(usuarios.router, prefix='/usuarios', tags=['usuarios'])
api_router.include_router(habitos.router, prefix='/habitos', tags=['habitos'])