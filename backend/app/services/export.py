"""
Servicio para exportar datos a CSV y PDF
"""
import csv
import io
from datetime import datetime
from typing import List, Dict, Any
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.enums import TA_CENTER, TA_LEFT

def export_clients_to_csv(clients: List[Dict[str, Any]]) -> bytes:
    """Exportar clientes a CSV"""
    output = io.StringIO()
    
    if not clients:
        return b""
    
    # Obtener todas las claves posibles
    fieldnames = set()
    for client in clients:
        fieldnames.update(client.keys())
    
    fieldnames = sorted(list(fieldnames))
    writer = csv.DictWriter(output, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(clients)
    
    return output.getvalue().encode('utf-8-sig')  # UTF-8 con BOM para Excel

def export_clients_to_pdf(clients: List[Dict[str, Any]], title: str = "Reporte de Clientes") -> bytes:
    """Exportar clientes a PDF"""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    elements = []
    
    # Estilos
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#1e293b'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    # Título
    elements.append(Paragraph(title, title_style))
    elements.append(Spacer(1, 0.2*inch))
    
    # Fecha
    date_style = ParagraphStyle(
        'DateStyle',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.grey,
        alignment=TA_CENTER
    )
    elements.append(Paragraph(f"Generado el: {datetime.now().strftime('%d/%m/%Y %H:%M')}", date_style))
    elements.append(Spacer(1, 0.3*inch))
    
    if not clients:
        elements.append(Paragraph("No hay datos para mostrar", styles['Normal']))
    else:
        # Preparar datos de la tabla
        data = [['Nombre', 'Correo', 'Teléfono', 'Estado', 'Temperatura', 'Fuente']]
        
        for client in clients:
            data.append([
                client.get('nombre', ''),
                client.get('correo', ''),
                client.get('telefono', ''),
                client.get('estado', ''),
                client.get('temperatura', ''),
                client.get('fuente', '')
            ])
        
        # Crear tabla
        table = Table(data)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3b82f6')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey])
        ]))
        
        elements.append(table)
    
    # Construir PDF
    doc.build(elements)
    buffer.seek(0)
    return buffer.read()

def export_dashboard_to_pdf(dashboard_data: Dict[str, Any]) -> bytes:
    """Exportar datos del dashboard a PDF"""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    elements = []
    
    # Estilos
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#1e293b'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    # Título
    elements.append(Paragraph("Reporte del Dashboard", title_style))
    elements.append(Spacer(1, 0.2*inch))
    
    # Fecha
    date_style = ParagraphStyle(
        'DateStyle',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.grey,
        alignment=TA_CENTER
    )
    elements.append(Paragraph(f"Generado el: {datetime.now().strftime('%d/%m/%Y %H:%M')}", date_style))
    elements.append(Spacer(1, 0.3*inch))
    
    # Métricas
    metrics_data = [
        ['Métrica', 'Valor'],
        ['Total Clientes', str(dashboard_data.get('total_clientes', 0))],
        ['Clientes Abiertos', str(dashboard_data.get('clientes_abiertos', 0))],
        ['Total Propiedades', str(dashboard_data.get('total_propiedades', 0))],
        ['Propiedades Activas', str(dashboard_data.get('propiedades_activas', 0))],
        ['Tareas Pendientes', str(dashboard_data.get('tareas_pendientes', 0))],
        ['Citas Programadas', str(dashboard_data.get('citas_programadas', 0))],
    ]
    
    table = Table(metrics_data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3b82f6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
    ]))
    
    elements.append(table)
    
    # Construir PDF
    doc.build(elements)
    buffer.seek(0)
    return buffer.read()

