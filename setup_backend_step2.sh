#!/bin/bash

echo "🚀 Configurando PASO 2 (Backend FastAPI completo)..."

# -------------------------
# Crear carpetas
# -------------------------
mkdir -p backend/app/{api,models,schemas,services,websocket,utils}

# -------------------------
# Archivo database.py
# -------------------------
cat << 'EOF' > backend/app/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://postgres:123456@localhost:5432/crm"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
EOF


# -------------------------
# MODELO CLIENTE
# -------------------------
mkdir -p backend/app/models

cat << 'EOF' > backend/app/models/client.py
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Client(Base):
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    correo = Column(String)
    telefono = Column(String)
    estado = Column(String, default="abierto")
    clasificacion = Column(String)
    propietario_id = Column(Integer)
    propiedad_id = Column(Integer)
    fuente = Column(String)
    etiquetas = Column(JSON)
    respuestas_formulario = Column(JSON)
    fecha_cierre = Column(DateTime)
    valor_cierre = Column(Float, default=0)
    temperatura = Column(String, default="frio")
    etapa_funnel = Column(Integer, ForeignKey("funnel_stages.id"))

    chat = relationship("ChatMessage", back_populates="client")
    notas = relationship("Note", back_populates="client")
    tareas = relationship("Task", back_populates="client")
EOF


# -------------------------
# MODELO FUNNEL
# -------------------------
cat << 'EOF' > backend/app/models/funnel.py
from sqlalchemy import Column, Integer, String
from app.database import Base

class FunnelStage(Base):
    __tablename__ = "funnel_stages"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    orden = Column(Integer, nullable=False)
    descripcion = Column(String)
EOF


# -------------------------
# MODELO CHAT
# -------------------------
cat << 'EOF' > backend/app/models/chat.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey("clients.id"))
    asesor_id = Column(Integer)
    mensaje = Column(String)
    tipo = Column(String, default="texto")
    fecha = Column(DateTime, default=datetime.utcnow)

    client = relationship("Client", back_populates="chat")
EOF


# -------------------------
# MODELO TAREAS
# -------------------------
cat << 'EOF' > backend/app/models/task.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey("clients.id"))
    asesor_id = Column(Integer)
    descripcion = Column(String)
    fecha_programada = Column(DateTime)
    estado = Column(String, default="pendiente")

    client = relationship("Client", back_populates="tareas")
EOF


# -------------------------
# MODELO NOTAS
#!/bin/bash

echo "🚀 Configurando PASO 2 (Backend FastAPI completo)..."

# -------------------------
# Crear carpetas
# -------------------------
mkdir -p backend/app/{api,models,schemas,services,websocket,utils}

# -------------------------
# Archivo database.py
# -------------------------
cat << 'EOF' > backend/app/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://postgres:123456@localhost:5432/crm"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
EOF


# -------------------------
# MODELO CLIENTE
# -------------------------
mkdir -p backend/app/models

cat << 'EOF' > backend/app/models/client.py
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Client(Base):
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    correo = Column(String)
    telefono = Column(String)
    estado = Column(String, default="abierto")
    clasificacion = Column(String)
    propietario_id = Column(Integer)
    propiedad_id = Column(Integer)
    fuente = Column(String)
    etiquetas = Column(JSON)
    respuestas_formulario = Column(JSON)
    fecha_cierre = Column(DateTime)
    valor_cierre = Column(Float, default=0)
    temperatura = Column(String, default="frio")
    etapa_funnel = Column(Integer, ForeignKey("funnel_stages.id"))

    chat = relationship("ChatMessage", back_populates="client")
    notas = relationship("Note", back_populates="client")
    tareas = relationship("Task", back_populates="client")
EOF


# -------------------------
# MODELO FUNNEL
# -------------------------
cat << 'EOF' > backend/app/models/funnel.py
from sqlalchemy import Column, Integer, String
from app.database import Base

class FunnelStage(Base):
    __tablename__ = "funnel_stages"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    orden = Column(Integer, nullable=False)
    descripcion = Column(String)
EOF


# -------------------------
# MODELO CHAT
# -------------------------
cat << 'EOF' > backend/app/models/chat.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey("clients.id"))
    asesor_id = Column(Integer)
    mensaje = Column(String)
    tipo = Column(String, default="texto")
    fecha = Column(DateTime, default=datetime.utcnow)

    client = relationship("Client", back_populates="chat")
EOF


# -------------------------
# MODELO TAREAS
# -------------------------
cat << 'EOF' > backend/app/models/task.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey("clients.id"))
    asesor_id = Column(Integer)
    descripcion = Column(String)
    fecha_programada = Column(DateTime)
    estado = Column(String, default="pendiente")

    client = relationship("Client", back_populates="tareas")
EOF


# -------------------------
# MODELO NOTAS
# -------------------------
cat << 'EOF' > backend/app/models/note.py
