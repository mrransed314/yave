@echo off
echo ========================================
echo Verificando conexion a PostgreSQL...
echo ========================================
echo.

REM Activar entorno virtual
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
    echo Entorno virtual activado
    echo.
) else (
    echo Advertencia: No se encontro el entorno virtual
    echo Ejecutando sin entorno virtual...
    echo.
)

REM Ejecutar script de verificacion
python verificar_conexion.py

pause

