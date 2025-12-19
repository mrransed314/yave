from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class FunnelStageBase(BaseModel):
    nombre: str
    orden: int
    descripcion: Optional[str] = None
    asesor_asignado_id: Optional[int] = None

class FunnelStageCreate(FunnelStageBase):
    funnel_id: int

class FunnelStage(FunnelStageBase):
    id: int
    funnel_id: int

    class Config:
        from_attributes = True

class FunnelBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    activo: bool = True

class FunnelCreate(FunnelBase):
    pass

class Funnel(FunnelBase):
    id: int
    orden: int
    stages: List[FunnelStage] = []

    class Config:
        from_attributes = True



