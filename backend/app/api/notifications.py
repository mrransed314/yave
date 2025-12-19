from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel
from app.database import get_db
from app.models.notification import Notification
from app.api.auth import get_current_user
from app.models.user import User
from app.services.notifications import (
    create_notification,
    get_user_notifications,
    mark_as_read,
    mark_all_as_read,
    get_unread_count
)

router = APIRouter()

class NotificationResponse(BaseModel):
    id: int
    tipo: str
    titulo: str
    mensaje: str
    leida: bool
    url_accion: Optional[str] = None
    fecha_creacion: datetime
    fecha_lectura: Optional[datetime] = None
    
    class Config:
        from_attributes = True

@router.get("/", response_model=List[NotificationResponse])
def get_notifications(
    limit: int = 20,
    unread_only: bool = False,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Obtener notificaciones del usuario actual"""
    notifications = get_user_notifications(db, current_user.id, limit, unread_only)
    return notifications

@router.get("/unread-count")
def get_unread_notifications_count(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Obtener conteo de notificaciones no leídas"""
    count = get_unread_count(db, current_user.id)
    return {"count": count}

@router.put("/{notification_id}/read")
def mark_notification_read(
    notification_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Marcar notificación como leída"""
    success = mark_as_read(db, notification_id, current_user.id)
    if not success:
        raise HTTPException(status_code=404, detail="Notificación no encontrada")
    return {"message": "Notificación marcada como leída"}

@router.put("/read-all")
def mark_all_notifications_read(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Marcar todas las notificaciones como leídas"""
    count = mark_all_as_read(db, current_user.id)
    return {"message": f"{count} notificaciones marcadas como leídas"}

