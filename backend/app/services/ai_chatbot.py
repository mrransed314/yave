"""
Servicio para integración con Google Gemini AI
"""
import google.generativeai as genai
import os
from typing import Optional, Dict, Any

# Configurar API key
GOOGLE_AI_API_KEY = os.getenv("GOOGLE_AI_API_KEY", "AIzaSyCqGchzVTIdeo286QIgRB5t_u936-LvP0U")

if GOOGLE_AI_API_KEY:
    genai.configure(api_key=GOOGLE_AI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')
else:
    model = None

def analyze_sentiment(message: str) -> Dict[str, Any]:
    """
    Analiza el sentimiento de un mensaje
    Retorna: {'sentimiento': 'positivo'|'neutro'|'negativo', 'score': float}
    """
    if not model:
        return {'sentimiento': 'neutro', 'score': 0.5}
    
    try:
        prompt = f"""
        Analiza el sentimiento del siguiente mensaje y responde SOLO con un JSON:
        {{
            "sentimiento": "positivo" o "neutro" o "negativo",
            "score": número entre 0 y 1
        }}
        
        Mensaje: {message}
        """
        
        response = model.generate_content(prompt)
        # Parsear respuesta (simplificado)
        text = response.text.strip()
        
        # Intentar extraer JSON
        import json
        import re
        json_match = re.search(r'\{[^}]+\}', text)
        if json_match:
            result = json.loads(json_match.group())
            return result
        
        # Fallback: análisis simple
        message_lower = message.lower()
        positive_words = ['gracias', 'excelente', 'perfecto', 'genial', 'bueno', 'sí', 'ok']
        negative_words = ['no', 'mal', 'problema', 'error', 'malo', 'terrible']
        
        positive_count = sum(1 for word in positive_words if word in message_lower)
        negative_count = sum(1 for word in negative_words if word in message_lower)
        
        if positive_count > negative_count:
            return {'sentimiento': 'positivo', 'score': 0.7}
        elif negative_count > positive_count:
            return {'sentimiento': 'negativo', 'score': 0.3}
        else:
            return {'sentimiento': 'neutro', 'score': 0.5}
            
    except Exception as e:
        print(f"Error analizando sentimiento: {e}")
        return {'sentimiento': 'neutro', 'score': 0.5}

def generate_response(context: str, client_info: Optional[Dict] = None) -> str:
    """
    Genera una respuesta automática usando IA
    """
    if not model:
        return "Lo siento, el asistente de IA no está disponible en este momento."
    
    try:
        client_context = ""
        if client_info:
            client_context = f"""
            Información del cliente:
            - Nombre: {client_info.get('nombre', 'N/A')}
            - Interés: {client_info.get('interes', 'N/A')}
            - Temperatura: {client_info.get('temperatura', 'N/A')}
            """
        
        prompt = f"""
        Eres un asistente virtual de una inmobiliaria llamada YAVE.
        {client_context}
        
        Contexto de la conversación: {context}
        
        Responde de manera profesional, amigable y concisa. 
        Si el cliente pregunta por propiedades, ofrece ayuda para buscar.
        Si pregunta por citas, ofrece agendar una visita.
        """
        
        response = model.generate_content(prompt)
        return response.text.strip()
        
    except Exception as e:
        print(f"Error generando respuesta: {e}")
        return "Disculpa, no pude procesar tu mensaje. Por favor intenta de nuevo."

def summarize_client_needs(messages: list) -> str:
    """
    Genera un resumen de las necesidades del cliente basado en los mensajes
    """
    if not model or not messages:
        return "No hay suficiente información para generar un resumen."
    
    try:
        conversation = "\n".join([f"{'Cliente' if m.get('es_cliente') else 'Asesor'}: {m.get('mensaje', '')}" 
                                   for m in messages[-10:]])  # Últimos 10 mensajes
        
        prompt = f"""
        Analiza la siguiente conversación y genera un resumen breve de las necesidades del cliente.
        Incluye: tipo de propiedad buscada, presupuesto aproximado, ubicación preferida, urgencia.
        
        Conversación:
        {conversation}
        
        Resumen:
        """
        
        response = model.generate_content(prompt)
        return response.text.strip()
        
    except Exception as e:
        print(f"Error generando resumen: {e}")
        return "Error al generar resumen de necesidades."
def profile_lead(form_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Agente 1: Lead Profiler
    Analiza los datos del formulario para detectar intención y clasificar.
    """
    if not model:
        return {'intencion': 'desconocida', 'clasificacion': 'frio', 'puntos_clave': []}
    
    try:
        prompt = f"""
        Analiza los datos del siguiente formulario de un lead y responde SOLO con un JSON:
        {{
            "intencion": "venta" o "arriendo" o "demo" o "dudas",
            "clasificacion": "frio" o "tibio" o "caliente",
            "puntos_clave": ["lista", "de", "intereses"],
            "resumen_perfil": "breve descripción"
        }}
        
        Datos: {form_data}
        """
        response = model.generate_content(prompt)
        import json
        import re
        json_match = re.search(r'\{[^}]+\}', response.text)
        if json_match:
            return json.loads(json_match.group())
        return {'intencion': 'desconocida', 'clasificacion': 'frio', 'puntos_clave': []}
    except Exception as e:
        print(f"Error en profile_lead: {e}")
        return {'intencion': 'error', 'clasificacion': 'frio'}

def calculate_score(client_data: Dict[str, Any]) -> int:
    """
    Agente 2: Lead Scoring AI
    Calcula un puntaje del 1 al 100 basado en la intención y actividad.
    """
    score = 0
    # Lógica base
    clasificacion = client_data.get('clasificacion', 'frio').lower()
    if clasificacion == 'caliente': score += 50
    elif clasificacion == 'tibio': score += 25
    
    intencion = client_data.get('intencion', '').lower()
    if intencion in ['venta', 'demo']: score += 30
    elif intencion == 'arriendo': score += 15
    
    # Otros factores (ej: tiene email y teléfono)
    if client_data.get('correo'): score += 10
    if client_data.get('telefono'): score += 10
    
    return min(score, 100)

def check_requires_action(messages: list) -> bool:
    """
    Agente 10: Response Watchdog
    Verifica si el lead pidió hablar con un humano o si la IA no sabe responder.
    """
    if not messages:
        return False
        
    last_messages = messages[-3:] # Analizar solo los últimos 3
    for m in last_messages:
        if not m.get('es_cliente'): continue
        text = m.get('mensaje', '').lower()
        # Palabras clave de escalación
        keywords = ['humano', 'persona', 'asesor', 'agente', 'hablar con alguien', 'no entiendo', 'ayuda']
        if any(key in text for key in keywords):
            return True
            
    return False
