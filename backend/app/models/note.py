from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clients.id"))
    asesor_id = Column(Integer)
    contenido = Column(String, nullable=False)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)

    client = relationship("Client", back_populates="notas")



