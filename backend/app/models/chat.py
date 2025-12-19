from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Float, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clients.id"))
    asesor_id = Column(Integer, ForeignKey("users.id"))
    mensaje = Column(String, nullable=False)
    tipo = Column(String, default="texto")  # texto, whatsapp, archivo, imagen
    es_cliente = Column(Boolean, default=True)
    es_bot = Column(Boolean, default=False)
    fecha = Column(DateTime, default=datetime.utcnow)
    
    # Análisis de IA
    sentimiento = Column(String)  # positivo, neutro, negativo
    sentimiento_score = Column(Float)
    intencion = Column(String)  # consulta, interesado, agendar, etc.
    
    # Archivos
    archivo_url = Column(String)
    metadata_json = Column(JSON)

    client = relationship("Client", back_populates="chat")
