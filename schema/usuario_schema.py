from pydantic import BaseModel as SCBaseModel
from typing import Optional

class UsuarioSchema(SCBaseModel):
    id: Optional[int] = None
    nome: str 
    email: str 

    
    class Config:
        from_attributes = True