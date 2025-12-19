"""
Modelo de Tags/Etiquetas
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

# Tabla de asociación para clientes y tags
client_tags = Base.metadata.tables.get('client_tags')
if client_tags is None:
    from sqlalchemy import Table, ForeignKey
    client_tags = Table(
        'client_tags',
        Base.metadata,
        Column('client_id', Integer, ForeignKey('clients.id'), primary_key=True),
        Column('tag_id', Integer, ForeignKey('tags.id'), primary_key=True)
    )

# Tabla de asociación para propiedades y tags
property_tags = Base.metadata.tables.get('property_tags')
if property_tags is None:
    from sqlalchemy import Table, ForeignKey
    property_tags = Table(
        'property_tags',
        Base.metadata,
        Column('property_id', Integer, ForeignKey('properties.id'), primary_key=True),
        Column('tag_id', Integer, ForeignKey('tags.id'), primary_key=True)
    )

class Tag(Base):
    __tablename__ = "tags"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False, unique=True)
    color = Column(String, default="#3b82f6")  # Color hexadecimal
    descripcion = Column(String)
    activo = Column(Boolean, default=True)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    clients = relationship("Client", secondary="client_tags", back_populates="tags")
    properties = relationship("Property", secondary="property_tags", back_populates="tags")

