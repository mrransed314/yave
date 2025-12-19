from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.database import get_db
from app.models.task import Task
from app.models.user import User
from app.schemas.task import Task as TaskSchema, TaskCreate, TaskUpdate
from app.api.auth import get_current_user
from app.services.notifications import create_notification

router = APIRouter()

@router.get("/", response_model=List[TaskSchema])
def get_tasks(
    skip: int = 0,
    limit: int = 100,
    estado: Optional[str] = None,
    asesor_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Obtener todas las tareas con filtros opcionales"""
    query = db.query(Task)
    
    if estado:
        query = query.filter(Task.estado == estado)
    if asesor_id:
        query = query.filter(Task.asesor_id == asesor_id)
    
    tasks = query.offset(skip).limit(limit).all()
    return tasks

@router.get("/pending", response_model=List[TaskSchema])
def get_pending_tasks(db: Session = Depends(get_db)):
    """Obtener tareas pendientes"""
    tasks = db.query(Task).filter(
        Task.completada == False,
        Task.fecha_programada <= datetime.utcnow()
    ).all()
    return tasks

@router.post("/", response_model=TaskSchema)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Crear una nueva tarea"""
    task_data = task.dict()
    
    # Si no se especifica asesor, usar el usuario actual
    if not task_data.get('asesor_id'):
        task_data['asesor_id'] = current_user.id
    
    db_task = Task(**task_data)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    
    # Crear notificación para el asesor asignado
    if db_task.asesor_id:
        create_notification(
            db=db,
            usuario_id=db_task.asesor_id,
            tipo='tarea',
            titulo='Nueva tarea asignada',
            mensaje=db_task.descripcion[:100],
            url_accion=f'/tasks',
            metadata_json={'tarea_id': db_task.id, 'cliente_id': db_task.cliente_id}
        )
    
    return db_task

@router.put("/{task_id}", response_model=TaskSchema)
def update_task(task_id: int, task_update: TaskUpdate, db: Session = Depends(get_db)):
    """Actualizar una tarea"""
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    
    update_data = task_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)
    
    db.commit()
    db.refresh(db_task)
    return db_task

@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Eliminar una tarea"""
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    
    db.delete(db_task)
    db.commit()
    return {"message": "Tarea eliminada exitosamente"}
