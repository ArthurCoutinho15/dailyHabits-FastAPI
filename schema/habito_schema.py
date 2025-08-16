from pydantic import BaseModel as SCBaseModel
from typing import Optional
from enum import Enum

class FrequenciaEnum(str, Enum):
    diario = 'diario'
    semanal = 'semanal'
    mensal = 'mensal'


class HabitoSchema(SCBaseModel):
    id: Optional[int] = None
    titulo: str 
    descricao: str 
    frequencia: FrequenciaEnum 
    usuario_id: int
    
    class Config:
        from_attributes = True