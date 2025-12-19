from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.funnel import Funnel, FunnelStage
from app.schemas.funnel import Funnel as FunnelSchema, FunnelCreate, FunnelStage as FunnelStageSchema, FunnelStageCreate

router = APIRouter()

@router.get("/", response_model=List[FunnelSchema])
def get_funnels(db: Session = Depends(get_db)):
    """Obtener todos los funnels"""
    funnels = db.query(Funnel).filter(Funnel.activo == True).all()
    return funnels

@router.get("/{funnel_id}", response_model=FunnelSchema)
def get_funnel(funnel_id: int, db: Session = Depends(get_db)):
    """Obtener un funnel por ID"""
    funnel = db.query(Funnel).filter(Funnel.id == funnel_id).first()
    if not funnel:
        raise HTTPException(status_code=404, detail="Funnel no encontrado")
    return funnel

@router.post("/", response_model=FunnelSchema)
def create_funnel(funnel: FunnelCreate, db: Session = Depends(get_db)):
    """Crear un nuevo funnel"""
    # Obtener el siguiente orden
    max_order = db.query(Funnel).count()
    db_funnel = Funnel(**funnel.dict(), orden=max_order + 1)
    db.add(db_funnel)
    db.commit()
    db.refresh(db_funnel)
    return db_funnel

@router.post("/{funnel_id}/stages", response_model=FunnelStageSchema)
def create_stage(funnel_id: int, stage: FunnelStageCreate, db: Session = Depends(get_db)):
    """Crear una nueva etapa en un funnel"""
    # Verificar que el funnel existe
    funnel = db.query(Funnel).filter(Funnel.id == funnel_id).first()
    if not funnel:
        raise HTTPException(status_code=404, detail="Funnel no encontrado")
    
    db_stage = FunnelStage(**stage.dict(), funnel_id=funnel_id)
    db.add(db_stage)
    db.commit()
    db.refresh(db_stage)
    return db_stage
