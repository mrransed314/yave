<<<<<<< HEAD
# YAVE CRM - Sistema de Gestión Inmobiliaria

CRM completo para inmobiliarias con funcionalidades de gestión de leads, chat, funnel de ventas, propiedades, calendario y dashboard. Desarrollado con Python (FastAPI), React y PostgreSQL.

## 🚀 Características

### Funcionalidades Principales

- **Gestión de Clientes/Leads**: Registro completo de información de clientes, seguimiento de temperatura, clasificación y fuentes
- **Vista de Chat**: Interfaz tipo WhatsApp para comunicación con clientes
- **Vista de Funnel**: Embudo de ventas personalizable con múltiples etapas
- **Gestión de Propiedades**: Catálogo completo de propiedades con activación/desactivación rápida
- **Calendario**: Gestión de citas y reuniones
- **Dashboard**: Panel de control con métricas y estadísticas
- **Tareas**: Sistema de tareas con notificaciones (en desarrollo)
- **Notas**: Anotaciones por cliente
- **Etiquetas**: Sistema de etiquetado personalizable

## 📋 Requisitos Previos

- Python 3.8+
- Node.js 16+
- PostgreSQL 12+
- npm o yarn

## 🛠️ Instalación

### 1. Backend (FastAPI)

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Base de Datos (PostgreSQL)

```bash
# Crear la base de datos
createdb crm

# O usando psql
psql -U postgres
CREATE DATABASE crm;
```

Actualizar las credenciales en `backend/app/database.py`:

```python
DATABASE_URL = "postgresql://crmadmin:toor314@localhost:5432/crm"
```

### 3. Frontend (React)

```bash
cd frontend
npm install
```

## 🚀 Ejecución

### Backend

```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

El API estará disponible en: http://localhost:8000
Documentación interactiva: http://localhost:8000/docs

### Frontend

```bash
cd frontend
npm run dev
```

La aplicación estará disponible en: http://localhost:5173

## 📁 Estructura del Proyecto

```
yave/
├── backend/
│   ├── app/
│   │   ├── api/          # Endpoints de la API
│   │   ├── models/       # Modelos de SQLAlchemy
│   │   ├── schemas/      # Schemas Pydantic
│   │   ├── database.py   # Configuración de BD
│   │   └── main.py       # Aplicación FastAPI
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/   # Componentes React
│   │   ├── pages/        # Páginas principales
│   │   ├── services/     # Servicios API
│   │   └── App.jsx
│   └── package.json
└── README.md
```

## 🗄️ Modelos de Datos

### Cliente
- Información personal (nombre, correo, teléfono)
- Estado (abierto/cerrado)
- Temperatura del lead (caliente, tibio, frío)
- Etapa del funnel
- Fuente del lead
- Etiquetas personalizadas

### Propiedad
- Información básica (nombre, tipo, dirección)
- Características (precio, área, habitaciones, baños)
- Imágenes
- Estado activo/inactivo

### Chat
- Mensajes por cliente
- Identificación de emisor (cliente/asesor)
- Timestamps

### Tareas
- Descripción
- Fecha programada
- Estado (pendiente/completada)
- Notificaciones

### Funnel
- Múltiples funnels personalizables
- Etapas configurables
- Asignación de asesores por etapa

## 🔌 API Endpoints

### Clientes
- `GET /api/clients` - Listar clientes
- `GET /api/clients/{id}` - Obtener cliente
- `POST /api/clients` - Crear cliente
- `PUT /api/clients/{id}` - Actualizar cliente
- `DELETE /api/clients/{id}` - Cerrar cliente

### Chat
- `GET /api/chat/client/{client_id}` - Obtener mensajes
- `POST /api/chat` - Crear mensaje

### Tareas
- `GET /api/tasks` - Listar tareas
- `GET /api/tasks/pending` - Tareas pendientes
- `POST /api/tasks` - Crear tarea
- `PUT /api/tasks/{id}` - Actualizar tarea

### Propiedades
- `GET /api/properties` - Listar propiedades
- `POST /api/properties` - Crear propiedad
- `PUT /api/properties/{id}` - Actualizar propiedad

### Funnel
- `GET /api/funnel` - Listar funnels
- `POST /api/funnel/{id}/stages` - Crear etapa

Ver documentación completa en `/docs` cuando el servidor esté ejecutándose.

## 🔐 Autenticación

Actualmente el sistema no tiene autenticación implementada. Se recomienda agregar:

- JWT tokens
- Autenticación por sesión
- Control de acceso basado en roles

## 🎨 Personalización

El sistema está diseñado para ser personalizable:

- Funnels configurables por inmobiliaria
- Etiquetas personalizadas
- Dashboard personalizable
- Fuentes de leads configurables

## 📝 Próximas Funcionalidades

- [ ] Sistema de notificaciones push para tareas
- [ ] Integración con Sylar para llamadas
- [ ] Chatbot con IA
- [ ] Round Robin para distribución de leads
- [ ] Análisis de sentimientos en chat
- [ ] App móvil (iOS/Android)
- [ ] Autenticación completa
- [ ] Módulo de cartera

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto es privado.

## 👥 Contacto

Para más información sobre YAVE CRM, contacta al equipo de desarrollo.

---

Desarrollado con ❤️ para el sector inmobiliario



=======
# yave
>>>>>>> 27cb0beda15ee7496defbdbf30d4b43478434a35
