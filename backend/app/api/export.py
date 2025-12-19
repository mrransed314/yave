from fastapi import APIRouter, Depends, Response
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime
from app.database import get_db
from app.models.client import Client
from app.api.auth import get_current_user
from app.models.user import User
from app.services.export import (
    export_clients_to_csv,
    export_clients_to_pdf,
    export_dashboard_to_pdf
)
# Importar funciones del dashboard directamente
from app.models.property import Property
from app.models.task import Task
from app.models.appointment import Appointment
from sqlalchemy import func

router = APIRouter()

@router.get("/clients/csv")
def export_clients_csv(
    estado: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Exportar clientes a CSV"""
    query = db.query(Client)
    if estado:
        query = query.filter(Client.estado == estado)
    
    clients = query.all()
    
    # Convertir a diccionarios
    clients_data = [
        {
            'id': c.id,
            'nombre': c.nombre,
            'correo': c.correo or '',
            'telefono': c.telefono or '',
            'estado': c.estado,
            'temperatura': c.temperatura or '',
            'fuente': c.fuente or '',
            'clasificacion': c.clasificacion or '',
            'fecha_creacion': c.fecha_creacion.isoformat() if c.fecha_creacion else ''
        }
        for c in clients
    ]
    
    csv_data = export_clients_to_csv(clients_data)
    
    return Response(
        content=csv_data,
        media_type="text/csv",
        headers={
            "Content-Disposition": f"attachment; filename=clientes_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        }
    )

@router.get("/clients/pdf")
def export_clients_pdf(
    estado: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Exportar clientes a PDF"""
    query = db.query(Client)
    if estado:
        query = query.filter(Client.estado == estado)
    
    clients = query.all()
    
    # Convertir a diccionarios
    clients_data = [
        {
            'nombre': c.nombre,
            'correo': c.correo or '',
            'telefono': c.telefono or '',
            'estado': c.estado,
            'temperatura': c.temperatura or '',
            'fuente': c.fuente or ''
        }
        for c in clients
    ]
    
    pdf_data = export_clients_to_pdf(clients_data, f"Reporte de Clientes - {estado or 'Todos'}")
    
    return Response(
        content=pdf_data,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f"attachment; filename=clientes_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        }
    )

@router.get("/dashboard/pdf")
def export_dashboard_pdf(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Exportar dashboard a PDF"""
    # Obtener datos del dashboard
    total_clientes = db.query(func.count(Client.id)).scalar() or 0
    clientes_abiertos = db.query(func.count(Client.id)).filter(Client.estado == 'abierto').scalar() or 0
    total_propiedades = db.query(func.count(Property.id)).scalar() or 0
    propiedades_activas = db.query(func.count(Property.id)).filter(Property.activa == True).scalar() or 0
    tareas_pendientes = db.query(func.count(Task.id)).filter(Task.completada == False).scalar() or 0
    citas_programadas = db.query(func.count(Appointment.id)).filter(Appointment.estado == 'pendiente').scalar() or 0
    
    dashboard_data = {
        'total_clientes': total_clientes,
        'clientes_abiertos': clientes_abiertos,
        'total_propiedades': total_propiedades,
        'propiedades_activas': propiedades_activas,
        'tareas_pendientes': tareas_pendientes,
        'citas_programadas': citas_programadas
    }
    
    pdf_data = export_dashboard_to_pdf(dashboard_data)
    
    return Response(
        content=pdf_data,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f"attachment; filename=dashboard_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        }
    )

