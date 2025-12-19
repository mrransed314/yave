from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Optional
from datetime import datetime, timedelta
from app.database import get_db
from app.models.client import Client
from app.models.task import Task
from app.models.appointment import Appointment
from app.models.funnel import FunnelStage
from app.models.property import Property

router = APIRouter()

@router.get("/stats")
def get_stats(
    fecha_desde: Optional[str] = None,
    fecha_hasta: Optional[str] = None,
    fuente: Optional[str] = None,
    temperatura: Optional[str] = None,
    etapa_funnel: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Obtener estadísticas del dashboard"""
    query = db.query(Client)
    
    # Aplicar filtros
    if fecha_desde:
        fecha_desde_dt = datetime.fromisoformat(fecha_desde.replace('Z', '+00:00'))
        query = query.filter(Client.fecha_creacion >= fecha_desde_dt)
    if fecha_hasta:
        fecha_hasta_dt = datetime.fromisoformat(fecha_hasta.replace('Z', '+00:00'))
        query = query.filter(Client.fecha_creacion <= fecha_hasta_dt)
    if fuente:
        query = query.filter(Client.fuente == fuente)
    if temperatura:
        query = query.filter(Client.temperatura == temperatura)
    if etapa_funnel:
        query = query.filter(Client.etapa_funnel == etapa_funnel)
    
    all_clients = query.all()
    
    # Calcular estadísticas
    oportunidades = len([c for c in all_clients if c.estado == "abierto"])
    valor_pipeline = sum([c.valor_cierre or 0 for c in all_clients if c.estado == "abierto"])
    total_clientes = len(all_clients)
    clientes_cerrados = len([c for c in all_clients if c.estado == "cerrado"])
    clientes_perdidos = len([c for c in all_clients if c.estado == "perdido"])
    clientes_abandonados = len([c for c in all_clients if c.estado == "abandonado"])
    clientes_ganados = len([c for c in all_clients if c.estado == "cerrado" and (c.valor_cierre or 0) > 0])
    
    tasa_conversion = (clientes_ganados / total_clientes * 100) if total_clientes > 0 else 0
    ingreso_ganado = sum([c.valor_cierre or 0 for c in all_clients if c.estado == "cerrado"])
    
    # Tareas pendientes
    tareas_pendientes = db.query(Task).filter(Task.completada == False).count()
    
    # Citas de hoy
    hoy = datetime.utcnow().date()
    citas_hoy = db.query(Appointment).filter(
        func.date(Appointment.fecha_hora) == hoy
    ).count()
    
    # Calcular cambios porcentuales (comparar con período anterior)
    fecha_inicio_periodo_anterior = None
    fecha_fin_periodo_anterior = None
    if fecha_desde and fecha_hasta:
        fecha_desde_dt = datetime.fromisoformat(fecha_desde.replace('Z', '+00:00'))
        fecha_hasta_dt = datetime.fromisoformat(fecha_hasta.replace('Z', '+00:00'))
        duracion = (fecha_hasta_dt - fecha_desde_dt).days
        fecha_fin_periodo_anterior = fecha_desde_dt - timedelta(days=1)
        fecha_inicio_periodo_anterior = fecha_fin_periodo_anterior - timedelta(days=duracion)
    
    # Calcular valores del período anterior para comparación
    oportunidades_anterior = oportunidades
    valor_pipeline_anterior = valor_pipeline
    ingreso_ganado_anterior = ingreso_ganado
    
    if fecha_inicio_periodo_anterior and fecha_fin_periodo_anterior:
        query_anterior = db.query(Client)
        if fecha_inicio_periodo_anterior:
            query_anterior = query_anterior.filter(Client.fecha_creacion >= fecha_inicio_periodo_anterior)
        if fecha_fin_periodo_anterior:
            query_anterior = query_anterior.filter(Client.fecha_creacion <= fecha_fin_periodo_anterior)
        if fuente:
            query_anterior = query_anterior.filter(Client.fuente == fuente)
        if temperatura:
            query_anterior = query_anterior.filter(Client.temperatura == temperatura)
        if etapa_funnel:
            query_anterior = query_anterior.filter(Client.etapa_funnel == etapa_funnel)
        
        clients_anterior = query_anterior.all()
        oportunidades_anterior = len([c for c in clients_anterior if c.estado == "abierto"])
        valor_pipeline_anterior = sum([c.valor_cierre or 0 for c in clients_anterior if c.estado == "abierto"])
        ingreso_ganado_anterior = sum([c.valor_cierre or 0 for c in clients_anterior if c.estado == "cerrado"])
    
    # Calcular porcentajes de cambio
    cambio_oportunidades = ((oportunidades - oportunidades_anterior) / oportunidades_anterior * 100) if oportunidades_anterior > 0 else 0
    cambio_valor = ((valor_pipeline - valor_pipeline_anterior) / valor_pipeline_anterior * 100) if valor_pipeline_anterior > 0 else 0
    cambio_ingreso = ((ingreso_ganado - ingreso_ganado_anterior) / ingreso_ganado_anterior * 100) if ingreso_ganado_anterior > 0 else 0
    
    return {
        "oportunidades": oportunidades,
        "valor_pipeline": valor_pipeline,
        "tasa_conversion": round(tasa_conversion, 2),
        "tareas_pendientes": tareas_pendientes,
        "citas_hoy": citas_hoy,
        "total_clientes": total_clientes,
        "clientes_cerrados": clientes_cerrados,
        "clientes_perdidos": clientes_perdidos,
        "clientes_abandonados": clientes_abandonados,
        "clientes_ganados": clientes_ganados,
        "ingreso_ganado": ingreso_ganado,
        "cambio_oportunidades": round(cambio_oportunidades, 2),
        "cambio_valor": round(cambio_valor, 2),
        "cambio_ingreso": round(cambio_ingreso, 2),
        "estado_distribucion": {
            "abierto": oportunidades,
            "perdido": clientes_perdidos,
            "abandonado": clientes_abandonados,
            "ganado": clientes_ganados
        }
    }

@router.get("/funnel-distribution")
def get_funnel_distribution(
    fecha_desde: Optional[str] = None,
    fecha_hasta: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Obtener distribución de leads por etapa del funnel con valores"""
    query = db.query(Client)
    if fecha_desde:
        fecha_desde_dt = datetime.fromisoformat(fecha_desde.replace('Z', '+00:00'))
        query = query.filter(Client.fecha_creacion >= fecha_desde_dt)
    if fecha_hasta:
        fecha_hasta_dt = datetime.fromisoformat(fecha_hasta.replace('Z', '+00:00'))
        query = query.filter(Client.fecha_creacion <= fecha_hasta_dt)
    
    clients = query.all()
    
    # Agrupar por etapa con valores
    stages = db.query(FunnelStage).order_by(FunnelStage.orden.asc()).all()
    distribution = []
    for stage in stages:
        clients_in_stage = [c for c in clients if c.etapa_funnel == stage.id]
        count = len(clients_in_stage)
        total_value = sum([c.valor_cierre or 0 for c in clients_in_stage])
        distribution.append({
            "name": stage.nombre,
            "value": count,
            "total_value": total_value
        })
    
    return distribution

@router.get("/phase-distribution")
def get_phase_distribution(
    fecha_desde: Optional[str] = None,
    fecha_hasta: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Obtener distribución por fases del funnel"""
    query = db.query(Client)
    if fecha_desde:
        fecha_desde_dt = datetime.fromisoformat(fecha_desde.replace('Z', '+00:00'))
        query = query.filter(Client.fecha_creacion >= fecha_desde_dt)
    if fecha_hasta:
        fecha_hasta_dt = datetime.fromisoformat(fecha_hasta.replace('Z', '+00:00'))
        query = query.filter(Client.fecha_creacion <= fecha_hasta_dt)
    
    clients = query.all()
    
    # Agrupar por etapa con porcentajes
    stages = db.query(FunnelStage).order_by(FunnelStage.orden.asc()).all()
    total = len(clients)
    distribution = []
    
    for stage in stages:
        count = len([c for c in clients if c.etapa_funnel == stage.id])
        percentage = (count / total * 100) if total > 0 else 0
        distribution.append({
            "name": stage.nombre,
            "value": count,
            "percentage": round(percentage, 2)
        })
    
    # Si no hay etapas, usar estados como fases
    if not stages and total > 0:
        estados = {}
        for client in clients:
            estado = client.estado or "sin_estado"
            estados[estado] = estados.get(estado, 0) + 1
        
        for estado, count in estados.items():
            percentage = (count / total * 100) if total > 0 else 0
            distribution.append({
                "name": estado.capitalize(),
                "value": count,
                "percentage": round(percentage, 2)
            })
    
    return {
        "total": total,
        "distribution": distribution
    }

@router.get("/lead-sources-report")
def get_lead_sources_report(
    fecha_desde: Optional[str] = None,
    fecha_hasta: Optional[str] = None,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Obtener reporte detallado de fuentes de leads"""
    query = db.query(Client)
    if fecha_desde:
        fecha_desde_dt = datetime.fromisoformat(fecha_desde.replace('Z', '+00:00'))
        query = query.filter(Client.fecha_creacion >= fecha_desde_dt)
    if fecha_hasta:
        fecha_hasta_dt = datetime.fromisoformat(fecha_hasta.replace('Z', '+00:00'))
        query = query.filter(Client.fecha_creacion <= fecha_hasta_dt)
    
    clients = query.all()
    
    # Agrupar por fuente
    sources = {}
    for client in clients:
        source = client.fuente or "Sin fuente"
        if source not in sources:
            sources[source] = {
                "fuente": source,
                "total_leads": 0,
                "valores_totales": 0,
                "abierto": 0,
                "ganado": 0,
                "perdido": 0,
                "abandonado": 0
            }
        
        sources[source]["total_leads"] += 1
        sources[source]["valores_totales"] += client.valor_cierre or 0
        
        if client.estado == "abierto":
            sources[source]["abierto"] += 1
        elif client.estado == "cerrado" and (client.valor_cierre or 0) > 0:
            sources[source]["ganado"] += 1
        elif client.estado == "perdido":
            sources[source]["perdido"] += 1
        elif client.estado == "abandonado":
            sources[source]["abandonado"] += 1
    
    # Calcular porcentaje de ganancia
    for source_data in sources.values():
        total = source_data["total_leads"]
        ganado = source_data["ganado"]
        source_data["porcentaje_ganancia"] = (ganado / total * 100) if total > 0 else 0
    
    # Convertir a lista y ordenar
    sources_list = list(sources.values())
    sources_list.sort(key=lambda x: x["total_leads"], reverse=True)
    
    # Paginación
    total_count = len(sources_list)
    paginated = sources_list[skip:skip + limit]
    
    return {
        "data": paginated,
        "total": total_count,
        "skip": skip,
        "limit": limit
    }

@router.get("/manual-actions")
def get_manual_actions(
    db: Session = Depends(get_db)
):
    """Obtener acciones manuales pendientes"""
    # Contar tareas pendientes por tipo
    tareas_telefono = db.query(Task).filter(
        Task.completada == False,
        Task.descripcion.ilike('%llamar%')
    ).count()
    
    tareas_sms = db.query(Task).filter(
        Task.completada == False,
        Task.descripcion.ilike('%sms%')
    ).count()
    
    total_pendiente = db.query(Task).filter(Task.completada == False).count()
    
    return {
        "telefono": tareas_telefono,
        "sms": tareas_sms,
        "total_pendiente": total_pendiente
    }

@router.get("/google-analytics")
def get_google_analytics(
    db: Session = Depends(get_db)
):
    """Obtener métricas simuladas de Google Analytics"""
    # Estas métricas serían normalmente obtenidas de Google Analytics API
    # Por ahora, simulamos basándonos en datos de clientes
    total_clientes = db.query(func.count(Client.id)).scalar() or 0
    
    # Simular métricas basadas en clientes
    total_visitas = total_clientes * 14.5  # Factor de conversión simulado
    total_page_views = total_visitas * 1.45
    direct_views = total_visitas * 0.487
    paid_views = total_visitas * 0.156
    social_views = total_visitas * 0.329
    organic_views = total_visitas * 0.061
    
    return {
        "total_clientes": round(total_visitas / 1000, 2),  # En miles
        "total_page_views": round(total_page_views / 1000, 2),
        "direct_views": round(direct_views / 1000, 2),
        "paid_views": round(paid_views / 1000, 2),
        "social_views": round(social_views / 1000, 2),
        "organic_views": round(organic_views / 1000, 2)
    }

@router.get("/tasks")
def get_dashboard_tasks(
    estado: Optional[str] = None,
    asesor_id: Optional[int] = None,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Obtener tareas para el dashboard"""
    query = db.query(Task)
    
    if estado == "pendiente":
        query = query.filter(Task.completada == False)
    if asesor_id:
        query = query.filter(Task.asesor_id == asesor_id)
    
    tasks = query.order_by(Task.fecha_programada.asc()).limit(limit).all()
    
    return [
        {
            "id": t.id,
            "descripcion": t.descripcion,
            "fecha_programada": t.fecha_programada.isoformat() if t.fecha_programada else None,
            "estado": t.estado,
            "completada": t.completada,
            "cliente_id": t.cliente_id
        }
        for t in tasks
    ]
