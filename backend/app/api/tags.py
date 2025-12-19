from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.tag import Tag
from app.schemas.tag import Tag as TagSchema, TagCreate, TagUpdate
from app.api.auth import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=List[TagSchema])
def get_tags(
    activo: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    """Obtener todos los tags"""
    query = db.query(Tag)
    if activo is not None:
        query = query.filter(Tag.activo == activo)
    return query.order_by(Tag.nombre.asc()).all()

@router.get("/{tag_id}", response_model=TagSchema)
def get_tag(tag_id: int, db: Session = Depends(get_db)):
    """Obtener un tag por ID"""
    tag = db.query(Tag).filter(Tag.id == tag_id).first()
    if not tag:
        raise HTTPException(status_code=404, detail="Tag no encontrado")
    return tag

@router.post("/", response_model=TagSchema)
def create_tag(
    tag: TagCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Crear un nuevo tag"""
    # Verificar si ya existe
    existing = db.query(Tag).filter(Tag.nombre == tag.nombre).first()
    if existing:
        raise HTTPException(status_code=400, detail="Ya existe un tag con ese nombre")
    
    db_tag = Tag(**tag.dict())
    db.add(db_tag)
    db.commit()
    db.refresh(db_tag)
    return db_tag

@router.put("/{tag_id}", response_model=TagSchema)
def update_tag(
    tag_id: int,
    tag_update: TagUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Actualizar un tag"""
    db_tag = db.query(Tag).filter(Tag.id == tag_id).first()
    if not db_tag:
        raise HTTPException(status_code=404, detail="Tag no encontrado")
    
    update_data = tag_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_tag, field, value)
    
    db.commit()
    db.refresh(db_tag)
    return db_tag

@router.delete("/{tag_id}")
def delete_tag(
    tag_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Eliminar un tag (soft delete)"""
    db_tag = db.query(Tag).filter(Tag.id == tag_id).first()
    if not db_tag:
        raise HTTPException(status_code=404, detail="Tag no encontrado")
    
    db_tag.activo = False
    db.commit()
    return {"message": "Tag desactivado exitosamente"}

@router.post("/{tag_id}/assign/client/{client_id}")
def assign_tag_to_client(
    tag_id: int,
    client_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Asignar un tag a un cliente"""
    from app.models.client import Client
    
    tag = db.query(Tag).filter(Tag.id == tag_id).first()
    client = db.query(Client).filter(Client.id == client_id).first()
    
    if not tag:
        raise HTTPException(status_code=404, detail="Tag no encontrado")
    if not client:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    
    if tag not in client.tags:
        client.tags.append(tag)
        db.commit()
    
    return {"message": "Tag asignado exitosamente"}

@router.delete("/{tag_id}/unassign/client/{client_id}")
def unassign_tag_from_client(
    tag_id: int,
    client_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Remover un tag de un cliente"""
    from app.models.client import Client
    
    tag = db.query(Tag).filter(Tag.id == tag_id).first()
    client = db.query(Client).filter(Client.id == client_id).first()
    
    if not tag:
        raise HTTPException(status_code=404, detail="Tag no encontrado")
    if not client:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    
    if tag in client.tags:
        client.tags.remove(tag)
        db.commit()
    
    return {"message": "Tag removido exitosamente"}

