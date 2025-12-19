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
    temperatura = Column(String, default="frio") # frio, tibio, caliente
    etapa_funnel = Column(Integer, ForeignKey("funnel_stages.id"))
    
    # GHL Parity Fields
    ai_active = Column(Boolean, default=True)
    requires_action = Column(Boolean, default=False)
    score = Column(Integer, default=0)
    intention = Column(String) # venta, arriendo, dudas, etc.
    fuente_detallada = Column(String) # Meta Ads, Google Ads, etc.

    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    fecha_actualizacion = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    chat = relationship("ChatMessage", back_populates="client")
    notas = relationship("Note", back_populates="client")
    tareas = relationship("Task", back_populates="client")
    tags = relationship("Tag", secondary="client_tags", back_populates="clients")
