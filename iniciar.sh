#!/bin/bash

# Script para inicializar el proyecto Kiosko Ariel (Linux/Mac)

echo "======================================"
echo "  KIOSKO ARIEL - INICIALIZADOR"
echo "======================================"
echo ""

# Verificar si Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 no está instalado"
    echo "Por favor, instala Python desde https://www.python.org/"
    exit 1
fi

echo "[1/3] Instalando dependencias..."
cd backend
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: No se pudieron instalar las dependencias"
    exit 1
fi

echo ""
echo "[2/3] Creando estructura de carpetas..."
cd ..
mkdir -p database
mkdir -p frontend/static

echo ""
echo "[3/3] Inicializando aplicación..."
echo ""
echo "======================================"
echo "   INICIANDO SERVIDOR"
echo "======================================"
echo ""
echo "Accede a:"
echo "   http://localhost:5000"
echo ""
echo "Credenciales de demo:"
echo "   Email: admin@ariel.com"
echo "   Contraseña: admin123"
echo ""
echo "Presiona Ctrl+C para detener el servidor"
echo "======================================"
echo ""

cd backend
python3 app.py
