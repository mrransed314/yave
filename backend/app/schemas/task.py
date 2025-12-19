from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TaskBase(BaseModel):
    descripcion: str
    fecha_programada: datetime
    estado: str = "pendiente"

class TaskCreate(TaskBase):
    cliente_id: int
    asesor_id: Optional[int] = None

class TaskUpdate(BaseModel):
    descripcion: Optional[str] = None
    fecha_programada: Optional[datetime] = None
    estado: Optional[str] = None
    completada: Optional[bool] = None

class Task(TaskBase):
    id: int
    cliente_id: int
    asesor_id: Optional[int] = None
    completada: bool = False
    notificada: bool = False

    class Config:
        from_attributes = True



