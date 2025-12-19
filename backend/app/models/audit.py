"""
Modelo de Auditoría
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON, Text
from datetime import datetime
from app.database import Base

class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("users.id"))
    accion = Column(String, nullable=False)  # crear, actualizar, eliminar, leer
    entidad_tipo = Column(String, nullable=False)  # cliente, propiedad, tarea, etc.
    entidad_id = Column(Integer)
    cambios_anteriores = Column(JSON, nullable=True)  # Estado anterior
    cambios_nuevos = Column(JSON, nullable=True)  # Estado nuevo
    ip_address = Column(String)
    user_agent = Column(String)
    fecha = Column(DateTime, default=datetime.utcnow, index=True)
    metadata_json = Column(JSON)

