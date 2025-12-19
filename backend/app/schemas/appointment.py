from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class AppointmentBase(BaseModel):
    titulo: str
    descripcion: Optional[str] = None
    fecha_hora: datetime
    tipo: str = "fisica"
    estado: str = "pendiente"
    link_virtual: Optional[str] = None
    direccion: Optional[str] = None

class AppointmentCreate(AppointmentBase):
    cliente_id: int
    asesor_id: Optional[int] = None

class AppointmentUpdate(BaseModel):
    titulo: Optional[str] = None
    descripcion: Optional[str] = None
    fecha_hora: Optional[datetime] = None
    tipo: Optional[str] = None
    estado: Optional[str] = None
    link_virtual: Optional[str] = None
    direccion: Optional[str] = None

class Appointment(AppointmentBase):
    id: int
    cliente_id: int
    asesor_id: Optional[int] = None
    fecha_creacion: datetime

    class Config:
        from_attributes = True



