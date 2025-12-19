"""
Script para verificar la conexión a PostgreSQL
"""
import sys
import os

# Agregar el directorio padre al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    import psycopg2
except ImportError:
    print("❌ Error: psycopg2 no está instalado")
    print("   Ejecuta: pip install psycopg2-binary")
    sys.exit(1)

try:
    from app.database import engine, DATABASE_URL
    from sqlalchemy import text
    
    print("🔍 Verificando conexión a PostgreSQL...")
    # Ocultar la contraseña en la salida
    url_display = str(engine.url).split('@')[-1] if '@' in str(engine.url) else str(engine.url)
    print(f"📍 Conexión: ...@{url_display}")
    print(f"📍 URL completa (oculta): {DATABASE_URL.split('@')[0].split('//')[0]}//***@***")
    print()
    
    # Intentar conectar
    with engine.connect() as conn:
        result = conn.execute(text("SELECT version();"))
        version = result.fetchone()[0]
        print("✅ Conexión exitosa!")
        print(f"📊 Versión de PostgreSQL: {version}")
        print()
        
        # Verificar si la base de datos existe
        result = conn.execute(text("SELECT current_database();"))
        db_name = result.fetchone()[0]
        print(f"🗄️ Base de datos actual: {db_name}")
        
except Exception as e:
    print("❌ Error de conexión:")
    print(f"   {str(e)}")
    print()
    print("🔧 Soluciones posibles:")
    print("   1. Verifica que PostgreSQL esté corriendo")
    print("   2. Verifica las credenciales en app/database.py")
    print("   3. Verifica que la base de datos 'crm' exista")
    print("   4. Verifica que el usuario tenga permisos")
    print()
    print("💡 Comandos útiles:")
    print("   # Crear la base de datos:")
    print("   psql -U postgres")
    print("   CREATE DATABASE crm;")
    print()
    print("   # O con usuario específico:")
    print("   CREATE USER crmadmin WITH PASSWORD 'toor314';")
    print("   CREATE DATABASE crm OWNER crmadmin;")
    sys.exit(1)

