from typing import List 
from fastapi import APIRouter, status, Depends, HTTPException, Response

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select 

from models.habito_model import HabitoModel

from core.deps import get_session 

from models.habito_model import HabitoModel
from schema.habito_schema import HabitoSchema

router = APIRouter()

@router.post('/', status_code=status.HTTP_201_CREATED, response_model=HabitoSchema)
async def post_habito(habito: HabitoSchema, db: AsyncSession = Depends(get_session)):
    novo_habito = HabitoModel(
        titulo=habito.titulo,
        descricao=habito.descricao,
        usuario_id=habito .usuario_id,
        frequencia=habito.frequencia
    )
    
    db.add(novo_habito)
    await db.commit()
    
    return novo_habito  

@router.get('/', response_model=List[HabitoSchema])
async def get_habitos(db: AsyncSession = Depends(get_session)):
    async with db as session:
        query = select(HabitoModel)
        result = await session.execute(query)
        habitos: List[HabitoSchema] = result.scalars().all()
        
        return habitos