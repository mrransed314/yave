from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.database import get_db
from app.models.audit import AuditLog
from app.schemas.audit import AuditLog as AuditLogSchema
from app.api.auth import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=List[AuditLogSchema])
def get_audit_logs(
    usuario_id: Optional[int] = None,
    entidad_tipo: Optional[str] = None,
    accion: Optional[str] = None,
    fecha_inicio: Optional[datetime] = None,
    fecha_fin: Optional[datetime] = None,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Obtener logs de auditoría"""
    # Solo administradores pueden ver logs
    if current_user.rol != 'admin':
        raise HTTPException(status_code=403, detail="No tienes permiso para ver logs de auditoría")
    
    query = db.query(AuditLog)
    
    if usuario_id:
        query = query.filter(AuditLog.usuario_id == usuario_id)
    if entidad_tipo:
        query = query.filter(AuditLog.entidad_tipo == entidad_tipo)
    if accion:
        query = query.filter(AuditLog.accion == accion)
    if fecha_inicio:
        query = query.filter(AuditLog.fecha >= fecha_inicio)
    if fecha_fin:
        query = query.filter(AuditLog.fecha <= fecha_fin)
    
    return query.order_by(AuditLog.fecha.desc()).limit(limit).all()

@router.get("/{log_id}", response_model=AuditLogSchema)
def get_audit_log(
    log_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Obtener un log de auditoría específico"""
    if current_user.rol != 'admin':
        raise HTTPException(status_code=403, detail="No tienes permiso para ver logs de auditoría")
    
    log = db.query(AuditLog).filter(AuditLog.id == log_id).first()
    if not log:
        raise HTTPException(status_code=404, detail="Log no encontrado")
    return log

