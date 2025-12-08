from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, JSON, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey("clients.id"))
    asesor_id = Column(Integer, ForeignKey("users.id"))
    es_cliente = Column(Boolean, default=False)  # True si el mensaje es del cliente, False si es del asesor
    mensaje = Column(String)
    tipo = Column(String, default="texto")  # texto, whatsapp, whatsapp_template, archivo, imagen
    fecha = Column(DateTime, default=datetime.utcnow)
    es_bot = Column(Boolean, default=False)  # True si es respuesta del chatbot
    sentimiento = Column(String)  # positivo, neutro, negativo
    sentimiento_score = Column(Float)  # Score del 1 al 10
    intencion = Column(String)  # consulta_propiedad, agendar_cita, etc.
    archivo_url = Column(String)  # URL del archivo adjunto
    metadata_json = Column(JSON)  # Metadata adicional (renombrado para evitar conflicto con SQLAlchemy)

    client = relationship("Client", back_populates="chat")
