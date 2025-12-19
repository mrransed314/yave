from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.workflow import Workflow, WorkflowExecution
from app.schemas.workflow import (
    Workflow as WorkflowSchema,
    WorkflowCreate,
    WorkflowUpdate,
    WorkflowExecution as WorkflowExecutionSchema
)
from app.api.auth import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=List[WorkflowSchema])
def get_workflows(
    activo: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    """Obtener todos los workflows"""
    query = db.query(Workflow)
    if activo is not None:
        query = query.filter(Workflow.activo == activo)
    return query.order_by(Workflow.fecha_creacion.desc()).all()

@router.get("/{workflow_id}", response_model=WorkflowSchema)
def get_workflow(workflow_id: int, db: Session = Depends(get_db)):
    """Obtener un workflow por ID"""
    workflow = db.query(Workflow).filter(Workflow.id == workflow_id).first()
    if not workflow:
        raise HTTPException(status_code=404, detail="Workflow no encontrado")
    return workflow

@router.post("/", response_model=WorkflowSchema)
def create_workflow(
    workflow: WorkflowCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Crear un nuevo workflow"""
    workflow_data = workflow.dict()
    workflow_data['creado_por'] = current_user.id
    db_workflow = Workflow(**workflow_data)
    db.add(db_workflow)
    db.commit()
    db.refresh(db_workflow)
    return db_workflow

@router.put("/{workflow_id}", response_model=WorkflowSchema)
def update_workflow(
    workflow_id: int,
    workflow_update: WorkflowUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Actualizar un workflow"""
    db_workflow = db.query(Workflow).filter(Workflow.id == workflow_id).first()
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow no encontrado")
    
    update_data = workflow_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_workflow, field, value)
    
    db.commit()
    db.refresh(db_workflow)
    return db_workflow

@router.delete("/{workflow_id}")
def delete_workflow(
    workflow_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Eliminar un workflow (soft delete)"""
    db_workflow = db.query(Workflow).filter(Workflow.id == workflow_id).first()
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow no encontrado")
    
    db_workflow.activo = False
    db.commit()
    return {"message": "Workflow desactivado exitosamente"}

@router.get("/{workflow_id}/executions", response_model=List[WorkflowExecutionSchema])
def get_workflow_executions(
    workflow_id: int,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Obtener ejecuciones de un workflow"""
    executions = db.query(WorkflowExecution).filter(
        WorkflowExecution.workflow_id == workflow_id
    ).order_by(WorkflowExecution.fecha_ejecucion.desc()).limit(limit).all()
    return executions

