"""
Modelo de notificaciones
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Notification(Base):
    __tablename__ = "notifications"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    tipo = Column(String, nullable=False)  # tarea, cita, mensaje, sistema, etc.
    titulo = Column(String, nullable=False)
    mensaje = Column(String, nullable=False)
    leida = Column(Boolean, default=False)
    url_accion = Column(String, nullable=True)  # URL para redirigir cuando se hace clic
    metadata_json = Column(JSON)  # Datos adicionales
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    fecha_lectura = Column(DateTime, nullable=True)
    
    # Relación
    usuario = relationship("User", backref="notifications")

