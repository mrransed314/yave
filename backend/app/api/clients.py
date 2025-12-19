from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.database import get_db
from app.models.client import Client
from app.models.user import User
from app.schemas.client import Client as ClientSchema, ClientCreate, ClientUpdate
from app.api.auth import get_current_user
from app.models.user import User as UserModel
from app.services.notifications import create_notification
from app.models.notification import Notification
from app.services.audit import log_audit_event
from app.services.workflows import check_and_execute_workflows
from app.services.ai_chatbot import profile_lead, calculate_score

router = APIRouter()

@router.get("/", response_model=List[ClientSchema])
def get_clients(
    skip: int = 0,
    limit: int = 100,
    estado: Optional[str] = None,
    propietario_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Obtener todos los clientes con filtros opcionales"""
    query = db.query(Client)
    
    if estado:
        query = query.filter(Client.estado == estado)
    if propietario_id:
        query = query.filter(Client.propietario_id == propietario_id)
    
    clients = query.offset(skip).limit(limit).all()
    return clients

@router.get("/{client_id}", response_model=ClientSchema)
def get_client(client_id: int, db: Session = Depends(get_db)):
    """Obtener un cliente por ID"""
    client = db.query(Client).filter(Client.id == client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return client

@router.post("/", response_model=ClientSchema)
def create_client(
    client: ClientCreate,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user)
):
    """Crear un nuevo cliente"""
    client_data = client.dict()
    
    # Si no se especifica propietario, asignar automáticamente con Round Robin
    if not client_data.get('propietario_id'):
        # Buscar asesor disponible con menos leads asignados
        available_agents = db.query(UserModel).filter(
            UserModel.rol == 'asesor',
            UserModel.activo == True,
            UserModel.disponible == True
        ).order_by(UserModel.leads_asignados.asc()).all()
        
        if available_agents:
            assigned_agent = available_agents[0]
            client_data['propietario_id'] = assigned_agent.id
            # Incrementar contador
            assigned_agent.leads_asignados += 1
            db.commit()
            
            # Crear notificación para el agente
            create_notification(
                db=db,
                usuario_id=assigned_agent.id,
                tipo='sistema',
                titulo='Nuevo lead asignado',
                mensaje=f'Se te ha asignado un nuevo lead: {client_data.get("nombre", "Sin nombre")}',
                url_accion=f'/clients',
                metadata_json={'cliente_id': None, 'tipo': 'nuevo_lead'}
            )
    
    db_client = Client(**client_data)
    
    # Ejecutar Perfilado de IA si hay respuestas de formulario
    if client_data.get('respuestas_formulario'):
        profile_results = profile_lead(client_data['respuestas_formulario'])
        db_client.intention = profile_results.get('intencion')
        db_client.temperatura = profile_results.get('clasificacion')
        # Calcular Score inicial
        db_client.score = calculate_score({
            'intencion': db_client.intention,
            'clasificacion': db_client.temperatura,
            'correo': db_client.correo,
            'telefono': db_client.telefono
        })

    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    
    # Actualizar notificación con el ID del cliente
    if db_client.propietario_id:
        notifications = db.query(Notification).filter(
            Notification.usuario_id == db_client.propietario_id,
            Notification.metadata_json['tipo'].astext == 'nuevo_lead'
        ).order_by(Notification.fecha_creacion.desc()).first()
        
        if notifications:
            if notifications.metadata_json:
                notifications.metadata_json['cliente_id'] = db_client.id
            else:
                notifications.metadata_json = {'cliente_id': db_client.id, 'tipo': 'nuevo_lead'}
            db.commit()
    
    # Registrar auditoría
    log_audit_event(
        db=db,
        usuario_id=current_user.id,
        accion='crear',
        entidad_tipo='cliente',
        entidad_id=db_client.id,
        cambios_nuevos=client_data
    )
    
    # Ejecutar workflows
    check_and_execute_workflows(
        db=db,
        trigger_tipo='nuevo_cliente',
        entidad_tipo='cliente',
        entidad_id=db_client.id
    )
    
    return db_client

@router.put("/{client_id}", response_model=ClientSchema)
def update_client(
    client_id: int,
    client_update: ClientUpdate,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user)
):
    """Actualizar un cliente"""
    db_client = db.query(Client).filter(Client.id == client_id).first()
    if not db_client:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    
    # Guardar estado anterior para auditoría
    estado_anterior = {
        'estado': db_client.estado,
        'etapa_funnel': db_client.etapa_funnel,
        'temperatura': db_client.temperatura,
        'propietario_id': db_client.propietario_id
    }
    
    update_data = client_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_client, field, value)
    
    db.commit()
    db.refresh(db_client)
    
    # Registrar auditoría
    log_audit_event(
        db=db,
        usuario_id=current_user.id,
        accion='actualizar',
        entidad_tipo='cliente',
        entidad_id=client_id,
        cambios_anteriores=estado_anterior,
        cambios_nuevos=update_data
    )
    
    # Ejecutar workflows si cambió la etapa
    if 'etapa_funnel' in update_data:
        check_and_execute_workflows(
            db=db,
            trigger_tipo='cambio_etapa',
            entidad_tipo='cliente',
            entidad_id=client_id,
            trigger_data={'etapa_id': update_data['etapa_funnel']}
        )
    
    return db_client

@router.delete("/{client_id}")
def delete_client(client_id: int, db: Session = Depends(get_db)):
    """Eliminar un cliente (soft delete)"""
    db_client = db.query(Client).filter(Client.id == client_id).first()
    if not db_client:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    
    db_client.estado = "cerrado"
    db.commit()
    return {"message": "Cliente cerrado exitosamente"}
