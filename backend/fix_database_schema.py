"""
Script para agregar columnas faltantes a la base de datos
"""
import os
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from urllib.parse import urlparse, quote_plus

# Obtener la URL de la base de datos
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://crmadmin:toor314@localhost:5432/crm"
)

def encode_database_url(url: str) -> str:
    """Codificar la URL de la base de datos para manejar caracteres especiales"""
    try:
        parsed = urlparse(url)
        if parsed.password:
            encoded_password = quote_plus(parsed.password, safe='')
            encoded_url = (
                f"{parsed.scheme}://"
                f"{parsed.username}:{encoded_password}@"
                f"{parsed.hostname or ''}"
                f"{f':{parsed.port}' if parsed.port else ''}"
                f"{parsed.path}"
                f"{f'?{parsed.query}' if parsed.query else ''}"
            )
            return encoded_url
    except Exception as e:
        print(f"⚠️ Advertencia al codificar URL: {e}")
    return url

DATABASE_URL = encode_database_url(DATABASE_URL)

def check_column_exists(cursor, table_name, column_name):
    """Verificar si una columna existe en una tabla"""
    cursor.execute("""
        SELECT 1 FROM information_schema.columns 
        WHERE table_name = %s AND column_name = %s
    """, (table_name, column_name))
    return cursor.fetchone() is not None

def add_column_if_not_exists(cursor, table_name, column_name, column_type):
    """Agregar una columna si no existe"""
    if not check_column_exists(cursor, table_name, column_name):
        try:
            cursor.execute(f"""
                ALTER TABLE {table_name} 
                ADD COLUMN {column_name} {column_type}
            """)
            print(f"✅ Columna {column_name} agregada a {table_name}")
            return True
        except Exception as e:
            print(f"❌ Error al agregar columna {column_name} a {table_name}: {e}")
            return False
    else:
        print(f"ℹ️  Columna {column_name} ya existe en {table_name}")
        return False

def main():
    try:
        # Conectar a la base de datos
        conn = psycopg2.connect(DATABASE_URL)
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()
        
        print("🔧 Verificando y agregando columnas faltantes...\n")
        
        # Agregar columnas a audit_logs
        add_column_if_not_exists(cursor, 'audit_logs', 'cambios_anteriores', 'JSON')
        add_column_if_not_exists(cursor, 'audit_logs', 'cambios_nuevos', 'JSON')
        add_column_if_not_exists(cursor, 'audit_logs', 'metadata_json', 'JSON')
        
        # Agregar columna a notifications
        add_column_if_not_exists(cursor, 'notifications', 'url_accion', 'VARCHAR')
        
        cursor.close()
        conn.close()
        
        print("\n✅ Proceso completado!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())

