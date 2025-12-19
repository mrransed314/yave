from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime

class WorkflowBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    trigger_tipo: str
    trigger_config: Optional[Dict[str, Any]] = None
    acciones: List[Dict[str, Any]]

class WorkflowCreate(WorkflowBase):
    pass

class WorkflowUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    trigger_tipo: Optional[str] = None
    trigger_config: Optional[Dict[str, Any]] = None
    acciones: Optional[List[Dict[str, Any]]] = None
    activo: Optional[bool] = None

class Workflow(WorkflowBase):
    id: int
    activo: bool
    fecha_creacion: datetime
    fecha_actualizacion: datetime
    creado_por: Optional[int] = None
    
    class Config:
        from_attributes = True

class WorkflowExecutionBase(BaseModel):
    workflow_id: int
    entidad_tipo: str
    entidad_id: int

class WorkflowExecution(WorkflowExecutionBase):
    id: int
    estado: str
    resultado: Optional[Dict[str, Any]] = None
    fecha_ejecucion: datetime
    fecha_completado: Optional[datetime] = None
    error_mensaje: Optional[str] = None
    
    class Config:
        from_attributes = True

