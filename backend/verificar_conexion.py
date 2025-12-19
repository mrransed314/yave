"""
Script rápido para verificar la conexión a PostgreSQL
"""
import sys
import os

# Configurar path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app.database import engine, DATABASE_URL
    from sqlalchemy import text
    
    print("="*60)
    print("🔍 Verificando conexión a PostgreSQL...")
    print("="*60)
    
    # Ocultar contraseña en la salida
    url_display = DATABASE_URL.split('@')[-1] if '@' in DATABASE_URL else DATABASE_URL
    print(f"📍 Base de datos: {url_display}")
    print()
    
    # Intentar conectar
    print("🔄 Intentando conectar...")
    with engine.connect() as conn:
        # Verificar versión de PostgreSQL
        result = conn.execute(text("SELECT version();"))
        version = result.fetchone()[0]
        print("✅ ¡Conexión exitosa!")
        print()
        print(f"📊 Versión de PostgreSQL:")
        print(f"   {version.split(',')[0]}")
        print()
        
        # Verificar base de datos actual
        result = conn.execute(text("SELECT current_database();"))
        db_name = result.fetchone()[0]
        print(f"🗄️ Base de datos actual: {db_name}")
        
        # Verificar usuario actual
        result = conn.execute(text("SELECT current_user;"))
        user = result.fetchone()[0]
        print(f"👤 Usuario actual: {user}")
        
        # Verificar privilegios (intentar crear una tabla temporal)
        print()
        print("🔐 Verificando privilegios...")
        try:
            conn.execute(text("CREATE TEMP TABLE test_privileges (id INT);"))
            conn.execute(text("DROP TABLE test_privileges;"))
            print("✅ Privilegios suficientes para crear tablas")
        except Exception as e:
            print(f"⚠️ Advertencia: {e}")
            print("   Puede que no tengas permisos para crear tablas")
        
    print()
    print("="*60)
    print("✅ ¡Todo está funcionando correctamente!")
    print("="*60)
    print()
    print("📝 Próximos pasos:")
    print("   1. Ejecutar: python init_db.py (para crear tablas y datos de ejemplo)")
    print("   2. O iniciar el servidor: uvicorn app.main:app --reload --port 8000")
    print()
    
except Exception as e:
    print()
    print("="*60)
    print("❌ Error de conexión")
    print("="*60)
    print(f"Error: {e}")
    print()
    print("🔧 Verifica:")
    print("   1. Que PostgreSQL esté corriendo")
    print("   2. Que la base de datos 'crm' exista")
    print("   3. Que el usuario 'crmadmin' tenga los permisos correctos")
    print("   4. Las credenciales en backend/app/database.py")
    print()
    sys.exit(1)
