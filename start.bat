@echo off
echo 🚀 Iniciando YAVE CRM...

REM Backend
echo 🐍 Iniciando backend...
cd backend
if not exist "venv" (
    echo 📦 Creando entorno virtual...
    python -m venv venv
)

call venv\Scripts\activate.bat

echo 📥 Instalando dependencias del backend...
pip install -r requirements.txt -q

echo 🗄️ Inicializando base de datos...
python init_db.py

echo ▶️ Iniciando servidor backend en http://localhost:8000...
start "YAVE Backend" cmd /k "uvicorn app.main:app --reload --port 8000"

cd ..

REM Frontend
echo ⚛️ Iniciando frontend...
cd frontend
if not exist "node_modules" (
    echo 📥 Instalando dependencias del frontend...
    call npm install
)

echo ▶️ Iniciando servidor frontend en http://localhost:5173...
start "YAVE Frontend" cmd /k "npm run dev"

cd ..

echo.
echo ✅ YAVE CRM está corriendo!
echo.
echo 📍 Backend: http://localhost:8000
echo 📍 Frontend: http://localhost:5173
echo 📍 API Docs: http://localhost:8000/docs
echo.
pause



