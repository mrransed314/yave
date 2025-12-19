from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime

class AuditLogBase(BaseModel):
    accion: str
    entidad_tipo: str
    entidad_id: Optional[int] = None
    cambios_anteriores: Optional[Dict[str, Any]] = None
    cambios_nuevos: Optional[Dict[str, Any]] = None

class AuditLog(AuditLogBase):
    id: int
    usuario_id: Optional[int] = None
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
    fecha: datetime
    metadata_json: Optional[Dict[str, Any]] = None
    
    class Config:
        from_attributes = True

