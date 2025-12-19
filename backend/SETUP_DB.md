# Configuración de Base de Datos - YAVE CRM

## Problema de Conexión

Si recibes un error `UnicodeDecodeError` o problemas de conexión, sigue estos pasos:

## Paso 1: Verificar que PostgreSQL esté corriendo

### Windows
```cmd
# Verificar el servicio
sc query postgresql-x64-XX

# O iniciar desde servicios de Windows
```

### Linux/Mac
```bash
# Verificar que esté corriendo
sudo systemctl status postgresql

# O iniciarlo
sudo systemctl start postgresql
```

## Paso 2: Crear la Base de Datos

### Opción A: Usando psql (Recomendado)

```bash
# Conectarse a PostgreSQL
psql -U postgres

# Crear la base de datos
CREATE DATABASE crm;

# O crear con usuario específico
CREATE USER crmadmin WITH PASSWORD 'toor314';
CREATE DATABASE crm OWNER crmadmin;
GRANT ALL PRIVILEGES ON DATABASE crm TO crmadmin;

# Salir
\q
```

### Opción B: Usando createdb

```bash
createdb -U postgres crm
```

## Paso 3: Configurar las Credenciales

Edita el archivo `backend/app/database.py`:

```python
DATABASE_URL = "postgresql://usuario:password@localhost:5432/crm"
```

**Ejemplos:**
- Si usas el usuario por defecto: `postgresql://postgres:123456@localhost:5432/crm`
- Si creaste un usuario específico: `postgresql://crmadmin:toor314@localhost:5432/crm`

**⚠️ Importante:** Si tu contraseña tiene caracteres especiales, puedes:
1. Escapar los caracteres en la URL
2. Usar una variable de entorno

### Usar Variable de Entorno (Recomendado)

**Windows:**
```cmd
set DATABASE_URL=postgresql://usuario:password@localhost:5432/crm
```

**Linux/Mac:**
```bash
export DATABASE_URL=postgresql://usuario:password@localhost:5432/crm
```

O crear un archivo `.env` en la carpeta `backend/`:
```
DATABASE_URL=postgresql://usuario:password@localhost:5432/crm
```

## Paso 4: Verificar la Conexión

Ejecuta el script de verificación:

```bash
cd backend
python check_db.py
```

Deberías ver:
```
✅ Conexión exitosa!
📊 Versión de PostgreSQL: ...
🗄️ Base de datos actual: crm
```

## Paso 5: Crear las Tablas

Una vez que la conexión funcione, crea las tablas:

```bash
cd backend
python init_db.py
```

## Solución de Problemas

### Error: "FATAL: password authentication failed"

- Verifica que la contraseña sea correcta
- Si olvidaste la contraseña, puedes cambiarla:
  ```sql
  ALTER USER postgres WITH PASSWORD 'nueva_password';
  ```

### Error: "database 'crm' does not exist"

- Crea la base de datos siguiendo el Paso 2

### Error: UnicodeDecodeError

- Verifica que no haya caracteres especiales en la contraseña sin escapar
- Usa una contraseña simple sin caracteres especiales para pruebas
- Usa variables de entorno para la URL de conexión

### Error: "could not connect to server"

- Verifica que PostgreSQL esté corriendo
- Verifica que el puerto sea 5432 (por defecto)
- Verifica que el host sea 'localhost'

### Cambiar el Puerto

Si PostgreSQL está en otro puerto, agrégalo a la URL:
```
postgresql://usuario:password@localhost:PUERTO/crm
```

## Configuración Segura para Producción

Para producción, siempre usa variables de entorno y nunca hardcodees credenciales:

1. Crea un archivo `.env`:
```env
DATABASE_URL=postgresql://usuario:password@host:5432/crm
```

2. Instala python-dotenv:
```bash
pip install python-dotenv
```

3. Carga las variables en `database.py`:
```python
from dotenv import load_dotenv
load_dotenv()
```

