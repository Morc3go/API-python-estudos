import enum  
from sqlalchemy import Column, Integer, String, DateTime, Enum as SAEnum  
from sqlalchemy.sql import func
from database import Base

class Prioridade(str, enum.Enum): 
    baixa = "baixa"
    media = "media"
    alta = "alta"

class Status(str, enum.Enum):  
    pendente = "pendente"
    em_andamento = "em_andamento"
    concluida = "concluida"

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, nullable=False)
    descricao = Column(String, nullable=True)
    status = Column(SAEnum(Status), default=Status.pendente)      
    prioridade = Column(SAEnum(Prioridade), default=Prioridade.media)  
    prazo = Column(DateTime, nullable=True)
    criado_em = Column(DateTime, server_default=func.now())