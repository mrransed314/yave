# Guía de Configuración - YAVE CRM

## 📋 Pasos de Instalación

### 1. Configurar PostgreSQL

Primero, asegúrate de tener PostgreSQL instalado y corriendo:

```bash
# Verificar que PostgreSQL está corriendo
pg_isready

# O en Windows, verificar el servicio
```

Crear la base de datos:

```sql
-- Conectarse a PostgreSQL
psql -U postgres

-- Crear la base de datos
CREATE DATABASE crm;

-- Opcional: Crear un usuario específico
CREATE USER yave_user WITH PASSWORD 'tu_password';
GRANT ALL PRIVILEGES ON DATABASE crm TO yave_user;
```

### 2. Configurar Backend

```bash
cd backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
# Editar backend/app/database.py con tus credenciales de PostgreSQL
# DATABASE_URL = "postgresql://usuario:password@localhost:5432/crm"

# Inicializar base de datos con datos de ejemplo
python init_db.py

# Iniciar servidor
uvicorn app.main:app --reload --port 8000
```

El backend estará disponible en:
- API: http://localhost:8000
- Documentación: http://localhost:8000/docs

### 3. Configurar Frontend

```bash
cd frontend

# Instalar dependencias
npm install

# Configurar variables de entorno (opcional)
# Crear archivo .env.local:
# VITE_API_URL=http://localhost:8000/api

# Iniciar servidor de desarrollo
npm run dev
```

El frontend estará disponible en: http://localhost:5173

## 🚀 Inicio Rápido

### Windows

Ejecutar el script `start.bat` que iniciará automáticamente ambos servidores:

```cmd
start.bat
```

### Linux/Mac

Ejecutar el script `start.sh`:

```bash
chmod +x start.sh
./start.sh
```

## 🔧 Configuración de Base de Datos

Edita el archivo `backend/app/database.py` para configurar tu conexión:

```python
DATABASE_URL = "postgresql://usuario:password@localhost:5432/crm"
```

## ✅ Verificación

1. **Backend**: Visita http://localhost:8000/health - deberías ver `{"status": "ok"}`
2. **API Docs**: Visita http://localhost:8000/docs - deberías ver la documentación interactiva
3. **Frontend**: Visita http://localhost:5173 - deberías ver la interfaz del CRM

## 📝 Datos de Ejemplo

El script `init_db.py` crea automáticamente:

- 2 usuarios (asesores)
- 2 propiedades
- 1 funnel con 6 etapas
- 2 clientes de ejemplo
- Mensajes de chat
- Tareas
- Citas

## 🔍 Solución de Problemas

### Error de conexión a PostgreSQL

- Verifica que PostgreSQL esté corriendo
- Verifica las credenciales en `database.py`
- Asegúrate de que la base de datos `crm` existe

### Error de puertos ocupados

- Backend usa el puerto 8000 por defecto
- Frontend usa el puerto 5173 por defecto
- Cambia los puertos si están ocupados

### Error de módulos faltantes

```bash
# Backend
pip install -r requirements.txt

# Frontend
npm install
```

## 📚 Recursos

- [Documentación FastAPI](https://fastapi.tiangolo.com/)
- [Documentación React](https://react.dev/)
- [Documentación PostgreSQL](https://www.postgresql.org/docs/)



