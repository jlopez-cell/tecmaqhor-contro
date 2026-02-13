#!/bin/bash
# Script de inicio para el sistema de control de cámaras de fermentación

echo "Iniciando Sistema de Control TECMAQHOR..."

# Verificar si existe entorno virtual
if [ ! -d "venv" ]; then
    echo "Creando entorno virtual..."
    python3 -m venv venv
fi

# Activar entorno virtual
source venv/bin/activate

# Instalar dependencias si es necesario
if [ ! -f "venv/.installed" ]; then
    echo "Instalando dependencias..."
    pip install -r requirements.txt
    touch venv/.installed
fi

# Crear directorio de logs si no existe
mkdir -p logs

# Verificar archivo .env
if [ ! -f ".env" ]; then
    echo "ADVERTENCIA: Archivo .env no encontrado. Copiando desde .env.example..."
    cp .env.example .env
    echo "Por favor, edita .env con la configuración correcta antes de continuar."
    exit 1
fi

# Iniciar aplicación
echo "Iniciando servidor..."
python app.py
