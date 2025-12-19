from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    correo = Column(String, unique=True, nullable=False, index=True)
    telefono = Column(String)
    rol = Column(String, default="asesor")  # asesor, admin, supervisor
    activo = Column(Boolean, default=True)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    # Para autenticación
    password_hash = Column(String)
    
    # Para Round Robin
    leads_asignados = Column(Integer, default=0)
    disponible = Column(Boolean, default=True)



