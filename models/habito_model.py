from core.configs import settings

from sqlalchemy import Column, Integer, String, Enum, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship

from datetime import datetime

import enum

class FrequenciaEnum(str, enum.Enum):
    diario = 'diario'
    semanal = 'semanal'
    mensal = 'mensal'
    
frequenciaEnum = FrequenciaEnum

class HabitoModel(settings.DBBaseModel):
    __tablename__ = 'habitos'
    
    id: int = Column(Integer, primary_key=True, autoincrement=True)
    titulo: str = Column(String(100))
    descricao: str = Column(String(100))
    frequencia: str = Column(Enum(FrequenciaEnum), default=FrequenciaEnum.diario)
    usuario_id = Column(Integer, ForeignKey('usuarios.id'), nullable=False)
    data_criacao = Column(TIMESTAMP, default=datetime.now)
    
    usuario = relationship("UsuarioModel", back_populates="habitos")
