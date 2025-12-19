from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional, List
from app.database import get_db
from app.models.chat import ChatMessage
from app.models.client import Client
from app.services.ai_chatbot import analyze_sentiment, generate_response, summarize_client_needs

router = APIRouter()

class AnalyzeRequest(BaseModel):
    message: str

class GenerateRequest(BaseModel):
    context: str
    client_id: Optional[int] = None

class SummarizeRequest(BaseModel):
    client_id: int

@router.post("/analyze-sentiment")
def analyze_message_sentiment(request: AnalyzeRequest):
    """Analizar el sentimiento de un mensaje"""
    result = analyze_sentiment(request.message)
    return result

@router.post("/generate-response")
def generate_ai_response(
    request: GenerateRequest,
    db: Session = Depends(get_db)
):
    """Generar respuesta automática usando IA"""
    client_info = None
    if request.client_id:
        client = db.query(Client).filter(Client.id == request.client_id).first()
        if client:
            client_info = {
                'nombre': client.nombre,
                'temperatura': client.temperatura,
                'interes': client.clasificacion
            }
    
    response = generate_response(request.context, client_info)
    return {"response": response}

@router.post("/summarize-needs")
def summarize_client_needs_endpoint(
    request: SummarizeRequest,
    db: Session = Depends(get_db)
):
    """Generar resumen de necesidades del cliente"""
    messages = db.query(ChatMessage).filter(
        ChatMessage.cliente_id == request.client_id
    ).order_by(ChatMessage.fecha.desc()).limit(20).all()
    
    messages_data = [
        {
            'mensaje': msg.mensaje,
            'es_cliente': msg.es_cliente
        }
        for msg in messages
    ]
    
    summary = summarize_client_needs(messages_data)
    return {"summary": summary}

