from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    nombre: str
    correo: EmailStr
    telefono: Optional[str] = None
    rol: str = "asesor"
    disponible: bool = True

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    nombre: Optional[str] = None
    telefono: Optional[str] = None
    rol: Optional[str] = None
    activo: Optional[bool] = None
    disponible: Optional[bool] = None

class User(UserBase):
    id: int
    activo: bool = True
    fecha_creacion: datetime

    class Config:
        from_attributes = True



