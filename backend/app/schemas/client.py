from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime

class ClientBase(BaseModel):
    nombre: str
    correo: Optional[EmailStr] = None
    telefono: Optional[str] = None
    estado: str = "abierto"
    clasificacion: Optional[str] = None
    propiedad_id: Optional[int] = None
    fuente: Optional[str] = None
    etiquetas: Optional[List[str]] = None
    respuestas_formulario: Optional[Dict[str, Any]] = None
    temperatura: str = "frio"
    etapa_funnel: Optional[int] = None
    ai_active: bool = True
    requires_action: bool = False
    score: int = 0
    intention: Optional[str] = None
    fuente_detallada: Optional[str] = None

class ClientCreate(ClientBase):
    propietario_id: Optional[int] = None

class ClientUpdate(BaseModel):
    nombre: Optional[str] = None
    correo: Optional[EmailStr] = None
    telefono: Optional[str] = None
    estado: Optional[str] = None
    clasificacion: Optional[str] = None
    propiedad_id: Optional[int] = None
    fuente: Optional[str] = None
    etiquetas: Optional[List[str]] = None
    temperatura: Optional[str] = None
    etapa_funnel: Optional[int] = None
    fecha_cierre: Optional[datetime] = None
    valor_cierre: Optional[float] = None
    ai_active: Optional[bool] = None
    requires_action: Optional[bool] = None
    score: Optional[int] = None
    intention: Optional[str] = None

class Client(ClientBase):
    id: int
    propietario_id: Optional[int] = None
    fecha_cierre: Optional[datetime] = None
    valor_cierre: float = 0
    fecha_creacion: datetime
    fecha_actualizacion: datetime

    class Config:
        from_attributes = True



