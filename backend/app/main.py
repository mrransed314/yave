from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.api import (
    clients, chat, tasks, notes, properties, users, 
    appointments, funnel, auth, dashboard, ai_chatbot, notifications,
    tags, message_templates, finance, export, workflows, audit
)

# Crear todas las tablas
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="YAVE CRM API",
    description="API para el sistema CRM YAVE",
    version="2.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(clients.router, prefix="/api/clients", tags=["clients"])
app.include_router(properties.router, prefix="/api/properties", tags=["properties"])
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(tasks.router, prefix="/api/tasks", tags=["tasks"])
app.include_router(notes.router, prefix="/api/notes", tags=["notes"])
app.include_router(appointments.router, prefix="/api/appointments", tags=["appointments"])
app.include_router(funnel.router, prefix="/api/funnel", tags=["funnel"])
app.include_router(dashboard.router, prefix="/api/dashboard", tags=["dashboard"])
app.include_router(ai_chatbot.router, prefix="/api/ai", tags=["ai"])
app.include_router(notifications.router, prefix="/api/notifications", tags=["notifications"])
app.include_router(tags.router, prefix="/api/tags", tags=["tags"])
app.include_router(message_templates.router, prefix="/api/message-templates", tags=["message-templates"])
app.include_router(finance.router, prefix="/api/finance", tags=["finance"])
app.include_router(export.router, prefix="/api/export", tags=["export"])
app.include_router(workflows.router, prefix="/api/workflows", tags=["workflows"])
app.include_router(audit.router, prefix="/api/audit", tags=["audit"])

@app.get("/")
def read_root():
    return {"message": "YAVE CRM API", "version": "2.0.0"}

@app.get("/api/health")
def health_check():
    return {"status": "ok"}
