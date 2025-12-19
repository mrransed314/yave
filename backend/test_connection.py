"""
Script para probar la conexión a PostgreSQL y diagnosticar problemas
"""
import sys
import os

# Configurar encoding para Windows
if sys.platform == 'win32':
    import locale
    try:
        locale.setlocale(locale.LC_ALL, 'es_ES.UTF-8')
    except:
        try:
            locale.setlocale(locale.LC_ALL, 'Spanish_Spain.1252')
        except:
            pass

try:
    import psycopg2
    from psycopg2 import sql
except ImportError:
    print("❌ Error: psycopg2 no está instalado")
    print("   Ejecuta: pip install psycopg2-binary")
    sys.exit(1)

def test_connection():
    """Probar conexión directa con psycopg2"""
    print("🔍 Probando conexión directa a PostgreSQL...")
    
    # Intentar diferentes configuraciones
    configs = [
        {
            "host": "localhost",
            "port": 5432,
            "database": "crm",
            "user": "crmadmin",
            "password": "toor314",
        },
        {
            "host": "localhost",
            "port": 5432,
            "database": "postgres",  # Intentar con base de datos por defecto
            "user": "postgres",
            "password": "123456",
        },
    ]
    
    for i, config in enumerate(configs, 1):
        print(f"\n📋 Intento {i}: {config['user']}@{config['host']}:{config['port']}/{config['database']}")
        try:
            conn = psycopg2.connect(**config)
            print("✅ ¡Conexión exitosa!")
            
            cur = conn.cursor()
            cur.execute("SELECT version();")
            version = cur.fetchone()[0]
            print(f"📊 Versión: {version}")
            
            cur.execute("SELECT current_database();")
            db_name = cur.fetchone()[0]
            print(f"🗄️ Base de datos: {db_name}")
            
            cur.close()
            conn.close()
            return config
        except psycopg2.OperationalError as e:
            print(f"❌ Error de conexión: {e}")
        except UnicodeDecodeError as e:
            print(f"❌ Error de codificación: {e}")
            print("   💡 Sugerencia: Verifica que la contraseña no tenga caracteres especiales problemáticos")
        except Exception as e:
            print(f"❌ Error inesperado: {e}")
    
    return None

def test_url_connection():
    """Probar conexión usando URL"""
    print("\n" + "="*50)
    print("🔍 Probando conexión usando URL...")
    
    urls = [
        "postgresql://crmadmin:toor314@localhost:5432/crm",
        "postgresql://postgres:123456@localhost:5432/crm",
    ]
    
    for url in urls:
        print(f"\n📋 Probando: {url.split('@')[0]}@***")
        try:
            from urllib.parse import urlparse, quote_plus
            
            # Parsear URL
            parsed = urlparse(url)
            
            # Codificar contraseña si es necesario
            if parsed.password:
                encoded_password = quote_plus(parsed.password)
                safe_url = f"{parsed.scheme}://{parsed.username}:{encoded_password}@{parsed.hostname}:{parsed.port}{parsed.path}"
            else:
                safe_url = url
            
            conn = psycopg2.connect(safe_url)
            print("✅ ¡Conexión exitosa con URL!")
            conn.close()
            return safe_url
        except Exception as e:
            print(f"❌ Error: {e}")
    
    return None

if __name__ == "__main__":
    print("="*50)
    print("🧪 Test de Conexión a PostgreSQL")
    print("="*50)
    
    # Probar conexión directa
    config = test_connection()
    
    # Probar conexión con URL
    url = test_url_connection()
    
    print("\n" + "="*50)
    if config or url:
        print("✅ Se encontró una conexión funcional")
        if config:
            print(f"\n📝 Configuración recomendada:")
            print(f"   DATABASE_URL = \"postgresql://{config['user']}:***@{config['host']}:{config['port']}/{config['database']}\"")
    else:
        print("❌ No se pudo establecer ninguna conexión")
        print("\n💡 Soluciones:")
        print("   1. Verifica que PostgreSQL esté corriendo")
        print("   2. Verifica que la base de datos 'crm' exista")
        print("   3. Verifica las credenciales en backend/app/database.py")
        print("   4. Si tu contraseña tiene caracteres especiales, cámbiala por una más simple")
    
    print("="*50)



