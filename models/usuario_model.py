from core.configs import settings

from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

class UsuarioModel(settings.DBBaseModel):
    __tablename__ = 'usuarios'
    
    id: int = Column(Integer, primary_key=True, autoincrement=True)
    nome: str = Column(String(100))
    email: str = Column(String(100))
    
    
    habitos = relationship("HabitoModel", back_populates="usuario")