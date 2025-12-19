from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clients.id"))
    asesor_id = Column(Integer)
    titulo = Column(String, nullable=False)
    descripcion = Column(String)
    fecha_hora = Column(DateTime, nullable=False)
    tipo = Column(String, default="fisica")  # fisica, virtual, llamada, bloqueo
    duracion = Column(Integer)  # en minutos
    estado = Column(String, default="pendiente")  # pendiente, confirmada, cancelada, aplazada
    link_virtual = Column(String)
    direccion = Column(String)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)

