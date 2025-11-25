from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Client(Base):
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    correo = Column(String)
    telefono = Column(String)
    estado = Column(String, default="abierto")
    clasificacion = Column(String)
    propietario_id = Column(Integer)
    propiedad_id = Column(Integer)
    fuente = Column(String)
    etiquetas = Column(JSON)
    respuestas_formulario = Column(JSON)
    fecha_cierre = Column(DateTime)
    valor_cierre = Column(Float, default=0)
    temperatura = Column(String, default="frio")
    etapa_funnel = Column(Integer, ForeignKey("funnel_stages.id"))

    chat = relationship("ChatMessage", back_populates="client")
    notas = relationship("Note", back_populates="client")
    tareas = relationship("Task", back_populates="client")
