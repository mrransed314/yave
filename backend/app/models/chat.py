from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey("clients.id"))
    asesor_id = Column(Integer)
    mensaje = Column(String)
    tipo = Column(String, default="texto")
    fecha = Column(DateTime, default=datetime.utcnow)

    client = relationship("Client", back_populates="chat")
