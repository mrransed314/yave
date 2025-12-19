# Solución para Error de Conexión a PostgreSQL

Si estás recibiendo un error `UnicodeDecodeError` o problemas de conexión, sigue estos pasos:

## 🔍 Paso 1: Verificar la Conexión

Ejecuta el script de diagnóstico:

```bash
cd backend
python test_connection.py
```

Este script probará diferentes configuraciones y te dirá cuál funciona.

## 🔧 Paso 2: Verificar que PostgreSQL esté Corriendo

### Windows
```cmd
# Verificar en Servicios de Windows
services.msc
# Buscar "postgresql" y verificar que esté "En ejecución"
```

### Linux/Mac
```bash
sudo systemctl status postgresql
```

## 📝 Paso 3: Crear/Verificar la Base de Datos

Conéctate a PostgreSQL:

```bash
psql -U postgres
```

Luego ejecuta:

```sql
-- Verificar si existe la base de datos
\l

-- Si no existe, créala
CREATE DATABASE crm;

-- Si necesitas crear un usuario
CREATE USER crmadmin WITH PASSWORD 'toor314';
GRANT ALL PRIVILEGES ON DATABASE crm TO crmadmin;
```

## ⚙️ Paso 4: Actualizar Credenciales

Edita `backend/app/database.py` y actualiza la URL de conexión:

```python
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://TU_USUARIO:TU_PASSWORD@localhost:5432/crm"
)
```

**Importante:** 
- Si tu contraseña tiene caracteres especiales como `@`, `#`, `$`, etc., pueden causar problemas
- Considera usar una contraseña simple solo con letras y números para pruebas
- O usa variables de entorno

### Usar Variable de Entorno (Recomendado)

**Windows:**
```cmd
set DATABASE_URL=postgresql://crmadmin:toor314@localhost:5432/crm
```

**Linux/Mac:**
```bash
export DATABASE_URL=postgresql://crmadmin:toor314@localhost:5432/crm
```

## ✅ Paso 5: Probar la Conexión

Después de actualizar las credenciales, prueba nuevamente:

```bash
python test_connection.py
```

Si funciona, intenta iniciar el servidor:

```bash
uvicorn app.main:app --reload --port 8000
```

## 🚨 Si el Problema Persiste

### Opción 1: Usar PostgreSQL con usuario por defecto

Si no tienes un usuario personalizado, usa el usuario `postgres` por defecto:

1. Verifica la contraseña del usuario `postgres`
2. Actualiza `database.py`:
   ```python
   DATABASE_URL = "postgresql://postgres:TU_PASSWORD@localhost:5432/crm"
   ```

### Opción 2: Crear Base de Datos Sin Usuario Personalizado

```sql
-- Conectarse como postgres
psql -U postgres

-- Crear la base de datos
CREATE DATABASE crm;

-- Usar la contraseña del usuario postgres en database.py
```

### Opción 3: Resetear Contraseña de PostgreSQL

Si olvidaste la contraseña:

**Windows:**
1. Edita `C:\Program Files\PostgreSQL\XX\data\pg_hba.conf`
2. Cambia `md5` a `trust` temporalmente
3. Reinicia PostgreSQL
4. Conéctate sin contraseña y cámbiala:
   ```sql
   ALTER USER postgres WITH PASSWORD 'nueva_password';
   ```
5. Revierte el cambio en `pg_hba.conf` (vuelve a `md5`)

**Linux:**
```bash
sudo -u postgres psql
ALTER USER postgres WITH PASSWORD 'nueva_password';
```

## 📞 Verificar Estado

Una vez configurado, verifica:

1. ✅ PostgreSQL está corriendo
2. ✅ La base de datos `crm` existe
3. ✅ Las credenciales son correctas
4. ✅ La conexión funciona (test_connection.py)

¡Ahora deberías poder iniciar el servidor sin problemas!



