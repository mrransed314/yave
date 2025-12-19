from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.database import Base

class Funnel(Base):
    __tablename__ = "funnels"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    descripcion = Column(String)
    activo = Column(Boolean, default=True)
    orden = Column(Integer, default=0)

    stages = relationship("FunnelStage", back_populates="funnel", order_by="FunnelStage.orden")

class FunnelStage(Base):
    __tablename__ = "funnel_stages"

    id = Column(Integer, primary_key=True, index=True)
    funnel_id = Column(Integer, ForeignKey("funnels.id"))
    nombre = Column(String, nullable=False)
    orden = Column(Integer, nullable=False)
    descripcion = Column(String)
    asesor_asignado_id = Column(Integer)  # Para asignar agente específico a cada etapa

    funnel = relationship("Funnel", back_populates="stages")
