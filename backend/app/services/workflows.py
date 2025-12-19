"""
Servicio para ejecutar workflows
"""
from sqlalchemy.orm import Session
from datetime import datetime
from typing import Dict, Any
from app.models.workflow import Workflow, WorkflowExecution
from app.models.client import Client
from app.models.task import Task
from app.models.appointment import Appointment
from app.services.notifications import create_notification

def execute_workflow(
    db: Session,
    workflow: Workflow,
    entidad_tipo: str,
    entidad_id: int
) -> WorkflowExecution:
    """Ejecutar un workflow"""
    execution = WorkflowExecution(
        workflow_id=workflow.id,
        entidad_tipo=entidad_tipo,
        entidad_id=entidad_id,
        estado="ejecutando"
    )
    db.add(execution)
    db.commit()
    
    try:
        resultado = []
        
        for accion in workflow.acciones:
            accion_tipo = accion.get('tipo')
            accion_config = accion.get('config', {})
            
            if accion_tipo == 'crear_notificacion':
                usuario_id = accion_config.get('usuario_id')
                titulo = accion_config.get('titulo', 'Notificación automática')
                mensaje = accion_config.get('mensaje', '')
                
                if usuario_id:
                    create_notification(
                        db=db,
                        usuario_id=usuario_id,
                        tipo='sistema',
                        titulo=titulo,
                        mensaje=mensaje,
                        metadata_json={'workflow_id': workflow.id, 'entidad_tipo': entidad_tipo, 'entidad_id': entidad_id}
                    )
                    resultado.append({'accion': 'crear_notificacion', 'estado': 'completado'})
            
            elif accion_tipo == 'crear_tarea':
                asesor_id = accion_config.get('asesor_id')
                descripcion = accion_config.get('descripcion', '')
                fecha_programada = accion_config.get('fecha_programada')
                
                if asesor_id and descripcion:
                    # Obtener cliente si es necesario
                    cliente_id = None
                    if entidad_tipo == 'cliente':
                        cliente_id = entidad_id
                    
                    nueva_tarea = Task(
                        cliente_id=cliente_id,
                        asesor_id=asesor_id,
                        descripcion=descripcion,
                        fecha_programada=datetime.fromisoformat(fecha_programada) if fecha_programada else datetime.utcnow(),
                        estado='pendiente',
                        completada=False
                    )
                    db.add(nueva_tarea)
                    db.commit()
                    resultado.append({'accion': 'crear_tarea', 'estado': 'completado', 'tarea_id': nueva_tarea.id})
            
            elif accion_tipo == 'cambiar_etapa_funnel':
                nueva_etapa = accion_config.get('etapa_id')
                
                if entidad_tipo == 'cliente' and nueva_etapa:
                    client = db.query(Client).filter(Client.id == entidad_id).first()
                    if client:
                        client.etapa_funnel = nueva_etapa
                        db.commit()
                        resultado.append({'accion': 'cambiar_etapa_funnel', 'estado': 'completado'})
            
            elif accion_tipo == 'asignar_asesor':
                asesor_id = accion_config.get('asesor_id')
                
                if entidad_tipo == 'cliente' and asesor_id:
                    client = db.query(Client).filter(Client.id == entidad_id).first()
                    if client:
                        client.propietario_id = asesor_id
                        db.commit()
                        resultado.append({'accion': 'asignar_asesor', 'estado': 'completado'})
        
        execution.estado = "completado"
        execution.resultado = resultado
        execution.fecha_completado = datetime.utcnow()
        
    except Exception as e:
        execution.estado = "error"
        execution.error_mensaje = str(e)
        execution.fecha_completado = datetime.utcnow()
    
    db.commit()
    return execution

def check_and_execute_workflows(
    db: Session,
    trigger_tipo: str,
    entidad_tipo: str,
    entidad_id: int,
    trigger_data: Dict[str, Any] = None
):
    """Verificar y ejecutar workflows que coincidan con el trigger"""
    workflows = db.query(Workflow).filter(
        Workflow.activo == True,
        Workflow.trigger_tipo == trigger_tipo
    ).all()
    
    for workflow in workflows:
        # Verificar condiciones del trigger
        trigger_config = workflow.trigger_config or {}
        should_execute = True
        
        # Aquí se pueden agregar más validaciones según el trigger_config
        if trigger_tipo == 'cambio_etapa' and trigger_data:
            etapa_requerida = trigger_config.get('etapa_id')
            if etapa_requerida and trigger_data.get('etapa_id') != etapa_requerida:
                should_execute = False
        
        if should_execute:
            execute_workflow(db, workflow, entidad_tipo, entidad_id)

