from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime

class PaymentBase(BaseModel):
    cliente_id: Optional[int] = None
    propiedad_id: Optional[int] = None
    monto: float
    tipo: str
    metodo_pago: str
    fecha_pago: datetime
    descripcion: Optional[str] = None
    metadata_json: Optional[Dict[str, Any]] = None

class PaymentCreate(PaymentBase):
    pass

class PaymentUpdate(BaseModel):
    monto: Optional[float] = None
    tipo: Optional[str] = None
    metodo_pago: Optional[str] = None
    fecha_pago: Optional[datetime] = None
    descripcion: Optional[str] = None

class Payment(PaymentBase):
    id: int
    fecha_creacion: datetime
    
    class Config:
        from_attributes = True

class ExpenseBase(BaseModel):
    concepto: str
    monto: float
    categoria: str
    fecha_gasto: datetime
    descripcion: Optional[str] = None
    metadata_json: Optional[Dict[str, Any]] = None

class ExpenseCreate(ExpenseBase):
    pass

class ExpenseUpdate(BaseModel):
    concepto: Optional[str] = None
    monto: Optional[float] = None
    categoria: Optional[str] = None
    fecha_gasto: Optional[datetime] = None
    descripcion: Optional[str] = None

class Expense(ExpenseBase):
    id: int
    creado_por: Optional[int] = None
    fecha_creacion: datetime
    
    class Config:
        from_attributes = True

