from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class MessageTemplateBase(BaseModel):
    nombre: str
    categoria: Optional[str] = None
    contenido: str
    variables: Optional[str] = None

class MessageTemplateCreate(MessageTemplateBase):
    pass

class MessageTemplateUpdate(BaseModel):
    nombre: Optional[str] = None
    categoria: Optional[str] = None
    contenido: Optional[str] = None
    variables: Optional[str] = None
    activo: Optional[bool] = None

class MessageTemplate(MessageTemplateBase):
    id: int
    activo: bool
    fecha_creacion: datetime
    fecha_actualizacion: datetime
    uso_count: int
    
    class Config:
        from_attributes = True

