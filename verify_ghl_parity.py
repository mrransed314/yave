import sys
import os
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from backend.app.services.ai_chatbot import profile_lead, calculate_score, check_requires_action
from backend.app.models.client import Client
from backend.app.database import SessionLocal, engine
from sqlalchemy import inspect

def test_ai_agents():
    print("Testing AI Agents...")
    
    # Test Profiler
    mock_form = {"interes": "Busco casa de 3 habitaciones en Bogotá", "presupuesto": "500M"}
    profile = profile_lead(mock_form)
    print(f"Profiler result: {profile}")
    
    # Test Scoring
    score = calculate_score({
        'clasificacion': 'caliente',
        'intencion': 'venta',
        'correo': 'test@example.com',
        'telefono': '123'
    })
    print(f"Scoring result (Expected ~100): {score}")
    
    # Test Watchdog
    messages = [{"mensaje": "necesito hablar con un asesor", "es_cliente": True}]
    requires = check_requires_action(messages)
    print(f"Watchdog result (Expected True): {requires}")

def verify_schema():
    print("\nVerifying Database Schema...")
    inspector = inspect(engine)
    columns = [c['name'] for c in inspector.get_columns('clients')]
    
    expected_fields = ['ai_active', 'requires_action', 'score', 'intention', 'fuente_detallada']
    missing = [f for f in expected_fields if f not in columns]
    
    if not missing:
        print("✅ All parity fields present in 'clients' table.")
    else:
        print(f"❌ Missing fields in 'clients' table: {missing}")

if __name__ == "__main__":
    test_ai_agents()
    verify_schema()
