# Sistema de Control Inteligente - Cámaras de Fermentación TECMAQHOR

Solución industrial para modernizar el sistema de control de cámaras de fermentación con interfaz visual inteligente y control por voz.

## Características

- **Visualización en tiempo real**: Temperatura, humedad, presiones, estado de compresor y ventiladores
- **Control de programas**: Visualización de programa activo, fase actual y configuración
- **Sistema de alarmas**: Detección y notificación visual y por voz de 15 tipos de alarmas
- **Interfaz táctil**: Diseñada para pantallas grandes táctiles tipo HMI industrial
- **Avisos por voz**: TTS local para notificaciones y alertas
- **Comunicación Modbus TCP**: Integración con controlador existente

## Requisitos

- Python 3.9 o superior
- Raspberry Pi o mini PC con Linux
- Conexión Modbus TCP al controlador
- Pantalla táctil (recomendado)

## Instalación

```bash
# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Editar .env con la configuración del controlador Modbus
```

## Uso

```bash
# Iniciar el servidor
python app.py

# Acceder a la interfaz web
# Abrir navegador en: http://localhost:5000
```

## Estructura del Proyecto

```
APP/
├── app.py                 # Aplicación principal Flask
├── modbus_client.py       # Cliente Modbus TCP
├── tts_engine.py         # Motor de Text-to-Speech
├── alarm_manager.py       # Gestor de alarmas
├── config.py             # Configuración
├── static/               # Archivos estáticos (CSS, JS, imágenes)
│   ├── css/
│   ├── js/
│   └── img/
├── templates/            # Plantillas HTML
│   └── index.html
└── logs/                 # Logs del sistema
```

## Configuración Modbus

El sistema lee los siguientes registros del controlador:
- Temperatura (cámara, descongelación, producto)
- Humedad
- Presiones (baja y alta)
- Estado de compresor y ventiladores
- Programa activo y fase actual
- Estado de alarmas

## Desarrollo

Este proyecto está diseñado para ejecutarse primero en Raspberry Pi y migrar posteriormente a panel PC industrial.
