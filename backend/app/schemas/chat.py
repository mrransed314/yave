from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ChatMessageBase(BaseModel):
    mensaje: str
    tipo: str = "texto"
    es_cliente: bool = False
    es_bot: bool = False
    archivo_url: Optional[str] = None
    sentimiento: Optional[str] = None
    sentimiento_score: Optional[float] = None
    intencion: Optional[str] = None

class ChatMessageCreate(ChatMessageBase):
    cliente_id: int
    asesor_id: Optional[int] = None

class ChatMessage(ChatMessageBase):
    id: int
    cliente_id: int
    asesor_id: Optional[int] = None
    fecha: datetime

    class Config:
        from_attributes = True



