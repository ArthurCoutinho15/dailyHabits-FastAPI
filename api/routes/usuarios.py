from typing import List
from fastapi import APIRouter, status, Depends, HTTPException, Response

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from core.deps import get_session

from models.usuario_model import UsuarioModel
from schema.usuario_schema import UsuarioSchema

router = APIRouter()

@router.post('/', status_code=status.HTTP_201_CREATED, response_model=UsuarioSchema)
async def post_usuario(usuario: UsuarioSchema, db: AsyncSession = Depends(get_session)):
    novo_usuario = UsuarioModel(
        nome=usuario.nome,
        email=usuario.email
    )
    
    db.add(novo_usuario)
    await db.commit()    
    
    return novo_usuario

@router.get('/', response_model=List[UsuarioSchema])
async def get_usuarios(db: AsyncSession = Depends(get_session)):
    async with db as session:
        query = select(UsuarioModel)
        result = await session.execute(query)
        usuarios: List[UsuarioSchema]= result.scalars().all()
        
        return usuarios