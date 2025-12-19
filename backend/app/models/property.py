from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    tipo = Column(String)  # Apartamento, Casa, Local, etc.
    direccion = Column(String)
    precio = Column(Float)
    area = Column(Float)  # Área en m²
    habitaciones = Column(Integer)
    banos = Column(Integer)
    descripcion = Column(String)
    imagenes = Column(JSON)  # Lista de URLs de imágenes
    caracteristicas = Column(JSON)  # Características adicionales
    activa = Column(Boolean, default=True)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    # clients = relationship("Client", back_populates="propiedad")
    tags = relationship("Tag", secondary="property_tags", back_populates="properties")
