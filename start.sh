#!/bin/bash

echo "🚀 Iniciando YAVE CRM..."

# Verificar si PostgreSQL está corriendo
echo "📊 Verificando PostgreSQL..."
if ! pg_isready -q; then
    echo "❌ PostgreSQL no está corriendo. Por favor inicia PostgreSQL primero."
    exit 1
fi

# Backend
echo "🐍 Iniciando backend..."
cd backend
if [ ! -d "venv" ]; then
    echo "📦 Creando entorno virtual..."
    python -m venv venv
fi

source venv/bin/activate 2>/dev/null || source venv/Scripts/activate 2>/dev/null

echo "📥 Instalando dependencias del backend..."
pip install -r requirements.txt -q

echo "🗄️ Inicializando base de datos..."
python init_db.py

echo "▶️ Iniciando servidor backend en http://localhost:8000..."
uvicorn app.main:app --reload --port 8000 &
BACKEND_PID=$!

cd ..

# Frontend
echo "⚛️ Iniciando frontend..."
cd frontend
if [ ! -d "node_modules" ]; then
    echo "📥 Instalando dependencias del frontend..."
    npm install
fi

echo "▶️ Iniciando servidor frontend en http://localhost:5173..."
npm run dev &
FRONTEND_PID=$!

cd ..

echo ""
echo "✅ YAVE CRM está corriendo!"
echo ""
echo "📍 Backend: http://localhost:8000"
echo "📍 Frontend: http://localhost:5173"
echo "📍 API Docs: http://localhost:8000/docs"
echo ""
echo "Presiona Ctrl+C para detener los servidores"

# Esperar por Ctrl+C
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT
wait



