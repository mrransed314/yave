"""
Modelos de Workflows y Automatizaciones
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, JSON, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Workflow(Base):
    __tablename__ = "workflows"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    descripcion = Column(Text)
    trigger_tipo = Column(String, nullable=False)  # nuevo_cliente, cambio_etapa, fecha, etc.
    trigger_config = Column(JSON)  # Configuración del trigger
    acciones = Column(JSON, nullable=False)  # Lista de acciones a ejecutar
    activo = Column(Boolean, default=True)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    fecha_actualizacion = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    creado_por = Column(Integer, ForeignKey("users.id"))

class WorkflowExecution(Base):
    __tablename__ = "workflow_executions"
    
    id = Column(Integer, primary_key=True, index=True)
    workflow_id = Column(Integer, ForeignKey("workflows.id"))
    entidad_tipo = Column(String)  # cliente, tarea, cita, etc.
    entidad_id = Column(Integer)
    estado = Column(String, default="pendiente")  # pendiente, ejecutando, completado, error
    resultado = Column(JSON)
    fecha_ejecucion = Column(DateTime, default=datetime.utcnow)
    fecha_completado = Column(DateTime)
    error_mensaje = Column(Text)

