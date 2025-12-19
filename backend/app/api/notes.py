from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime
from app.database import get_db
from app.models.note import Note

router = APIRouter()

class NoteCreate(BaseModel):
    cliente_id: int
    asesor_id: Optional[int] = None
    contenido: str

class NoteSchema(BaseModel):
    id: int
    cliente_id: int
    asesor_id: Optional[int] = None
    contenido: str
    fecha_creacion: datetime

    class Config:
        from_attributes = True

@router.get("/client/{client_id}", response_model=List[NoteSchema])
def get_notes(client_id: int, db: Session = Depends(get_db)):
    """Obtener todas las notas de un cliente"""
    notes = db.query(Note).filter(
        Note.cliente_id == client_id
    ).order_by(Note.fecha_creacion.desc()).all()
    return notes

@router.post("/", response_model=NoteSchema)
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    """Crear una nueva nota"""
    db_note = Note(**note.dict())
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note

@router.delete("/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    """Eliminar una nota"""
    db_note = db.query(Note).filter(Note.id == note_id).first()
    if not db_note:
        raise HTTPException(status_code=404, detail="Nota no encontrada")
    
    db.delete(db_note)
    db.commit()
    return {"message": "Nota eliminada exitosamente"}

