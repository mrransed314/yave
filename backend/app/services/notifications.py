"""
Servicio para gestionar notificaciones
"""
from sqlalchemy.orm import Session
from datetime import datetime
from typing import Optional, Dict, Any
from app.models.notification import Notification
from app.models.user import User

def create_notification(
    db: Session,
    usuario_id: int,
    tipo: str,
    titulo: str,
    mensaje: str,
    url_accion: Optional[str] = None,
    metadata_json: Optional[Dict[str, Any]] = None
) -> Notification:
    """Crear una nueva notificación"""
    notification = Notification(
        usuario_id=usuario_id,
        tipo=tipo,
        titulo=titulo,
        mensaje=mensaje,
        url_accion=url_accion,
        metadata_json=metadata_json or {},
        leida=False,
        fecha_creacion=datetime.utcnow()
    )
    db.add(notification)
    db.commit()
    db.refresh(notification)
    return notification

def get_user_notifications(
    db: Session,
    usuario_id: int,
    limit: int = 20,
    unread_only: bool = False
) -> list:
    """Obtener notificaciones de un usuario"""
    query = db.query(Notification).filter(Notification.usuario_id == usuario_id)
    
    if unread_only:
        query = query.filter(Notification.leida == False)
    
    return query.order_by(Notification.fecha_creacion.desc()).limit(limit).all()

def mark_as_read(db: Session, notification_id: int, usuario_id: int) -> bool:
    """Marcar notificación como leída"""
    notification = db.query(Notification).filter(
        Notification.id == notification_id,
        Notification.usuario_id == usuario_id
    ).first()
    
    if notification:
        notification.leida = True
        notification.fecha_lectura = datetime.utcnow()
        db.commit()
        return True
    return False

def mark_all_as_read(db: Session, usuario_id: int) -> int:
    """Marcar todas las notificaciones como leídas"""
    count = db.query(Notification).filter(
        Notification.usuario_id == usuario_id,
        Notification.leida == False
    ).update({
        'leida': True,
        'fecha_lectura': datetime.utcnow()
    })
    db.commit()
    return count

def get_unread_count(db: Session, usuario_id: int) -> int:
    """Obtener conteo de notificaciones no leídas"""
    return db.query(Notification).filter(
        Notification.usuario_id == usuario_id,
        Notification.leida == False
    ).count()

