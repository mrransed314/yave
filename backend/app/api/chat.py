from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.database import get_db
from app.models.chat import ChatMessage
from app.models.client import Client
from app.schemas.chat import ChatMessage as ChatMessageSchema, ChatMessageCreate
from app.api.auth import get_current_user
from app.models.user import User
from app.services.ai_chatbot import analyze_sentiment, generate_response
from app.services.notifications import create_notification

router = APIRouter()

@router.get("/client/{client_id}", response_model=List[ChatMessageSchema])
def get_messages_by_client(
    client_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Obtener todos los mensajes de un cliente"""
    messages = db.query(ChatMessage).filter(
        ChatMessage.cliente_id == client_id
    ).order_by(ChatMessage.fecha.asc()).all()
    return messages

@router.post("/", response_model=ChatMessageSchema)
def create_message(
    message: ChatMessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Crear un nuevo mensaje"""
    # Analizar sentimiento si es mensaje del cliente
    sentiment_data = None
    if message.es_cliente:
        sentiment_result = analyze_sentiment(message.mensaje)
        sentiment_data = sentiment_result
    
    # Crear mensaje
    message_data = message.dict()
    if sentiment_data:
        message_data['sentimiento'] = sentiment_data.get('sentimiento')
        message_data['sentimiento_score'] = sentiment_data.get('score')
    
    db_message = ChatMessage(**message_data)
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    
    # Crear notificación si es mensaje del cliente
    if message.es_cliente:
        client = db.query(Client).filter(Client.id == message.cliente_id).first()
        if client and client.propietario_id:
            create_notification(
                db=db,
                usuario_id=client.propietario_id,
                tipo='mensaje',
                titulo=f'Nuevo mensaje de {client.nombre}',
                mensaje=message.mensaje[:100],
                url_accion=f'/chat?client={client.id}',
                metadata_json={'cliente_id': client.id, 'mensaje_id': db_message.id}
            )
    
    return db_message

@router.post("/ai-response")
def get_ai_response(
    client_id: int,
    context: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Obtener respuesta de IA para un cliente"""
    client = db.query(Client).filter(Client.id == client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    
    client_info = {
        'nombre': client.nombre,
        'temperatura': client.temperatura,
        'interes': client.clasificacion
    }
    
    response = generate_response(context, client_info)
    return {"response": response}
