"""
Modelo de Plantillas de Mensajes
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from datetime import datetime
from app.database import Base

class MessageTemplate(Base):
    __tablename__ = "message_templates"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    categoria = Column(String)  # bienvenida, seguimiento, cierre, etc.
    contenido = Column(Text, nullable=False)
    variables = Column(String)  # JSON string con variables disponibles
    activo = Column(Boolean, default=True)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    fecha_actualizacion = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    uso_count = Column(Integer, default=0)  # Contador de uso

