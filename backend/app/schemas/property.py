from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime

class PropertyBase(BaseModel):
    nombre: str
    tipo: Optional[str] = None
    direccion: Optional[str] = None
    precio: Optional[float] = None
    area: Optional[float] = None
    habitaciones: Optional[int] = None
    banos: Optional[int] = None
    descripcion: Optional[str] = None
    imagenes: Optional[List[str]] = None
    caracteristicas: Optional[Dict[str, Any]] = None

class PropertyCreate(PropertyBase):
    pass

class PropertyUpdate(BaseModel):
    nombre: Optional[str] = None
    tipo: Optional[str] = None
    direccion: Optional[str] = None
    precio: Optional[float] = None
    area: Optional[float] = None
    habitaciones: Optional[int] = None
    banos: Optional[int] = None
    descripcion: Optional[str] = None
    imagenes: Optional[List[str]] = None
    activa: Optional[bool] = None
    caracteristicas: Optional[Dict[str, Any]] = None

class Property(PropertyBase):
    id: int
    activa: bool = True
    fecha_creacion: datetime

    class Config:
        from_attributes = True



