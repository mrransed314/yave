from sqlalchemy import Column, Integer, String
from app.database import Base

class FunnelStage(Base):
    __tablename__ = "funnel_stages"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    orden = Column(Integer, nullable=False)
    descripcion = Column(String)
