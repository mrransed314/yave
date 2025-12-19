from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.property import Property
from app.schemas.property import Property as PropertySchema, PropertyCreate, PropertyUpdate

router = APIRouter()

@router.get("/", response_model=List[PropertySchema])
def get_properties(
    skip: int = 0,
    limit: int = 100,
    activa: Optional[bool] = None,
    tipo: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Obtener todas las propiedades con filtros opcionales"""
    query = db.query(Property)
    
    if activa is not None:
        query = query.filter(Property.activa == activa)
    if tipo:
        query = query.filter(Property.tipo == tipo)
    
    properties = query.offset(skip).limit(limit).all()
    return properties

@router.get("/{property_id}", response_model=PropertySchema)
def get_property(property_id: int, db: Session = Depends(get_db)):
    """Obtener una propiedad por ID"""
    property = db.query(Property).filter(Property.id == property_id).first()
    if not property:
        raise HTTPException(status_code=404, detail="Propiedad no encontrada")
    return property

@router.post("/", response_model=PropertySchema)
def create_property(property: PropertyCreate, db: Session = Depends(get_db)):
    """Crear una nueva propiedad"""
    db_property = Property(**property.dict())
    db.add(db_property)
    db.commit()
    db.refresh(db_property)
    return db_property

@router.put("/{property_id}", response_model=PropertySchema)
def update_property(property_id: int, property_update: PropertyUpdate, db: Session = Depends(get_db)):
    """Actualizar una propiedad"""
    db_property = db.query(Property).filter(Property.id == property_id).first()
    if not db_property:
        raise HTTPException(status_code=404, detail="Propiedad no encontrada")
    
    update_data = property_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_property, field, value)
    
    db.commit()
    db.refresh(db_property)
    return db_property

@router.delete("/{property_id}")
def delete_property(property_id: int, db: Session = Depends(get_db)):
    """Eliminar una propiedad (soft delete)"""
    db_property = db.query(Property).filter(Property.id == property_id).first()
    if not db_property:
        raise HTTPException(status_code=404, detail="Propiedad no encontrada")
    
    db_property.activa = False
    db.commit()
    return {"message": "Propiedad desactivada exitosamente"}



