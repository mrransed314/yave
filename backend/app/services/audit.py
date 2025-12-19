"""
Servicio para registrar eventos de auditoría
"""
from sqlalchemy.orm import Session
from datetime import datetime
from typing import Optional, Dict, Any
from app.models.audit import AuditLog

def log_audit_event(
    db: Session,
    usuario_id: Optional[int],
    accion: str,
    entidad_tipo: str,
    entidad_id: Optional[int] = None,
    cambios_anteriores: Optional[Dict[str, Any]] = None,
    cambios_nuevos: Optional[Dict[str, Any]] = None,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
    metadata_json: Optional[Dict[str, Any]] = None
) -> AuditLog:
    """Registrar un evento de auditoría"""
    audit_log = AuditLog(
        usuario_id=usuario_id,
        accion=accion,
        entidad_tipo=entidad_tipo,
        entidad_id=entidad_id,
        cambios_anteriores=cambios_anteriores,
        cambios_nuevos=cambios_nuevos,
        ip_address=ip_address,
        user_agent=user_agent,
        metadata_json=metadata_json or {},
        fecha=datetime.utcnow()
    )
    db.add(audit_log)
    db.commit()
    db.refresh(audit_log)
    return audit_log

