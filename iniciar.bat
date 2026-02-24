@echo off
REM Script para inicializar el proyecto Kiosko Ariel

echo ======================================
echo   KIOSKO ARIEL - INICIALIZADOR
echo ======================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no está instalado o no está en el PATH
    echo Por favor, instala Python desde https://www.python.org/
    pause
    exit /b 1
)

echo [1/3] Instalando dependencias...
cd backend
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: No se pudieron instalar las dependencias
    pause
    exit /b 1
)

echo.
echo [2/3] Creando estructura de carpetas...
cd ..
if not exist "database" mkdir database
if not exist "frontend\static" mkdir "frontend\static"

echo.
echo [3/3] Inicializando aplicación...
echo.
echo ======================================
echo   INICIANDO SERVIDOR
echo ======================================
echo.
echo Accede a:
echo   http://localhost:5000
echo.
echo Credenciales de demo:
echo   Email: admin@ariel.com
echo   Contraseña: admin123
echo.
echo Presiona Ctrl+C para detener el servidor
echo ======================================
echo.

cd backend
python app.py

pause
