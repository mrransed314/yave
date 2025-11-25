#!/bin/bash

echo "🚀 Creando estructura del CRM Inmobiliario..."

mkdir -p crm_inmobiliario
cd crm_inmobiliario

# -------------------------
# BACKEND FASTAPI
# -------------------------
echo "📦 Creando Backend FastAPI..."

mkdir -p backend/app/{api,models,schemas,services,websocket}
mkdir -p backend/app/utils

touch backend/app/main.py
touch backend/app/database.py
touch backend/app/api/__init__.py
touch backend/app/models/__init__.py
touch backend/app/schemas/__init__.py
touch backend/app/services/__init__.py
touch backend/app/websocket/__init__.py
touch backend/app/utils/__init__.py
touch backend/requirements.txt

echo 'from fastapi import FastAPI

app = FastAPI(title="CRM Inmobiliario")

@app.get("/")
def home():
    return {"message": "CRM funcionando"}' > backend/app/main.py


echo "fastapi
uvicorn
sqlalchemy
psycopg2
python-multipart
pydantic
pydantic[email]
passlib[bcrypt]
python-jose[cryptography]
requests" > backend/requirements.txt


# -------------------------
# FRONTEND REACT + VITE
# -------------------------
echo "🎨 Creando Frontend React..."

mkdir -p frontend/src/{components,pages,routes,context,services}
touch frontend/index.html
touch frontend/src/main.jsx
touch frontend/src/App.jsx

echo '<!DOCTYPE html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <title>CRM Inmobiliario</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>' > frontend/index.html

echo 'import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";
ReactDOM.createRoot(document.getElementById("root")).render(<App />);' > frontend/src/main.jsx

echo 'export default function App() {
  return <h1>CRM Inmobiliario React 🚀</h1>;
}' > frontend/src/App.jsx


# -------------------------
# MOBILE REACT NATIVE
# -------------------------
echo "📱 Creando App Móvil..."

mkdir -p mobile
touch mobile/README.txt
echo "Aquí irá tu app en React Native (Expo o CLI)" > mobile/README.txt

# -------------------------
# DONE!
# -------------------------
echo "✅ Proyecto CRM COMPLETO creado."
