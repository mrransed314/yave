from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TagBase(BaseModel):
    nombre: str
    color: str = "#3b82f6"
    descripcion: Optional[str] = None

class TagCreate(TagBase):
    pass

class TagUpdate(BaseModel):
    nombre: Optional[str] = None
    color: Optional[str] = None
    descripcion: Optional[str] = None
    activo: Optional[bool] = None

class Tag(TagBase):
    id: int
    activo: bool
    fecha_creacion: datetime
    
    class Config:
        from_attributes = True

