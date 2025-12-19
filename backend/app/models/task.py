from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey("clients.id"))
    asesor_id = Column(Integer, ForeignKey("users.id"))
    completada = Column(Boolean, default=False)
    notificada = Column(Boolean, default=False)  # Para controlar las notificaciones
    descripcion = Column(String)
    fecha_programada = Column(DateTime)
    estado = Column(String, default="pendiente")

    client = relationship("Client", back_populates="tareas")
