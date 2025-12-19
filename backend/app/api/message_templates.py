from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
import json
from app.database import get_db
from app.models.message_template import MessageTemplate
from app.schemas.message_template import (
    MessageTemplate as MessageTemplateSchema,
    MessageTemplateCreate,
    MessageTemplateUpdate
)
from app.api.auth import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=List[MessageTemplateSchema])
def get_templates(
    categoria: Optional[str] = None,
    activo: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    """Obtener todas las plantillas"""
    query = db.query(MessageTemplate)
    
    if categoria:
        query = query.filter(MessageTemplate.categoria == categoria)
    if activo is not None:
        query = query.filter(MessageTemplate.activo == activo)
    
    return query.order_by(MessageTemplate.uso_count.desc(), MessageTemplate.nombre.asc()).all()

@router.get("/{template_id}", response_model=MessageTemplateSchema)
def get_template(template_id: int, db: Session = Depends(get_db)):
    """Obtener una plantilla por ID"""
    template = db.query(MessageTemplate).filter(MessageTemplate.id == template_id).first()
    if not template:
        raise HTTPException(status_code=404, detail="Plantilla no encontrada")
    return template

@router.post("/", response_model=MessageTemplateSchema)
def create_template(
    template: MessageTemplateCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Crear una nueva plantilla"""
    db_template = MessageTemplate(**template.dict())
    db.add(db_template)
    db.commit()
    db.refresh(db_template)
    return db_template

@router.put("/{template_id}", response_model=MessageTemplateSchema)
def update_template(
    template_id: int,
    template_update: MessageTemplateUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Actualizar una plantilla"""
    db_template = db.query(MessageTemplate).filter(MessageTemplate.id == template_id).first()
    if not db_template:
        raise HTTPException(status_code=404, detail="Plantilla no encontrada")
    
    update_data = template_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_template, field, value)
    
    db.commit()
    db.refresh(db_template)
    return db_template

@router.delete("/{template_id}")
def delete_template(
    template_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Eliminar una plantilla (soft delete)"""
    db_template = db.query(MessageTemplate).filter(MessageTemplate.id == template_id).first()
    if not db_template:
        raise HTTPException(status_code=404, detail="Plantilla no encontrada")
    
    db_template.activo = False
    db.commit()
    return {"message": "Plantilla desactivada exitosamente"}

@router.post("/{template_id}/process")
def process_template(
    template_id: int,
    variables: dict,
    db: Session = Depends(get_db)
):
    """Procesar una plantilla con variables"""
    template = db.query(MessageTemplate).filter(MessageTemplate.id == template_id).first()
    if not template:
        raise HTTPException(status_code=404, detail="Plantilla no encontrada")
    
    # Reemplazar variables en el contenido
    contenido = template.contenido
    for key, value in variables.items():
        contenido = contenido.replace(f"{{{key}}}", str(value))
    
    # Incrementar contador de uso
    template.uso_count += 1
    db.commit()
    
    return {"mensaje": contenido}

