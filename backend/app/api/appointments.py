from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.database import get_db
from app.models.appointment import Appointment
from app.models.user import User
from app.schemas.appointment import Appointment as AppointmentSchema, AppointmentCreate, AppointmentUpdate
from app.api.auth import get_current_user
from app.services.notifications import create_notification

router = APIRouter()

@router.get("/", response_model=List[AppointmentSchema])
def get_appointments(
    skip: int = 0,
    limit: int = 100,
    estado: Optional[str] = None,
    asesor_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Obtener todas las citas con filtros opcionales"""
    query = db.query(Appointment)
    
    if estado:
        query = query.filter(Appointment.estado == estado)
    if asesor_id:
        query = query.filter(Appointment.asesor_id == asesor_id)
    
    appointments = query.offset(skip).limit(limit).all()
    return appointments

@router.get("/{appointment_id}", response_model=AppointmentSchema)
def get_appointment(appointment_id: int, db: Session = Depends(get_db)):
    """Obtener una cita por ID"""
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    return appointment

@router.post("/", response_model=AppointmentSchema)
def create_appointment(
    appointment: AppointmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Crear una nueva cita"""
    appointment_data = appointment.dict()
    
    # Si no se especifica asesor, usar el usuario actual
    if not appointment_data.get('asesor_id'):
        appointment_data['asesor_id'] = current_user.id
    
    db_appointment = Appointment(**appointment_data)
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    
    # Crear notificación para el asesor asignado
    if db_appointment.asesor_id:
        create_notification(
            db=db,
            usuario_id=db_appointment.asesor_id,
            tipo='cita',
            titulo='Nueva cita programada',
            mensaje=f'{db_appointment.titulo} - {db_appointment.fecha_hora.strftime("%d/%m/%Y %H:%M")}',
            url_accion=f'/calendar',
            metadata_json={'cita_id': db_appointment.id, 'cliente_id': db_appointment.cliente_id}
        )
    
    return db_appointment

@router.put("/{appointment_id}", response_model=AppointmentSchema)
def update_appointment(appointment_id: int, appointment_update: AppointmentUpdate, db: Session = Depends(get_db)):
    """Actualizar una cita"""
    db_appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if not db_appointment:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    
    update_data = appointment_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_appointment, field, value)
    
    db.commit()
    db.refresh(db_appointment)
    return db_appointment

@router.delete("/{appointment_id}")
def delete_appointment(appointment_id: int, db: Session = Depends(get_db)):
    """Eliminar una cita"""
    db_appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if not db_appointment:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    
    db.delete(db_appointment)
    db.commit()
    return {"message": "Cita eliminada exitosamente"}
