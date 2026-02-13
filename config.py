"""
Configuración del sistema de control de cámaras de fermentación
"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuración principal de la aplicación"""
    
    # Modbus TCP
    MODBUS_HOST = os.getenv('MODBUS_HOST', '192.168.1.100')
    MODBUS_PORT = int(os.getenv('MODBUS_PORT', 502))
    MODBUS_TIMEOUT = int(os.getenv('MODBUS_TIMEOUT', 5))
    
    # Flask
    FLASK_HOST = os.getenv('FLASK_HOST', '0.0.0.0')
    FLASK_PORT = int(os.getenv('FLASK_PORT', 5000))
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    
    # TTS
    TTS_ENABLED = os.getenv('TTS_ENABLED', 'True').lower() == 'true'
    TTS_LANGUAGE = os.getenv('TTS_LANGUAGE', 'es')
    TTS_RATE = int(os.getenv('TTS_RATE', 150))
    TTS_VOLUME = float(os.getenv('TTS_VOLUME', 0.9))
    
    # Actualización
    UPDATE_INTERVAL = float(os.getenv('UPDATE_INTERVAL', 1.0))
    
    # Mapeo de registros Modbus (ajustar según documentación del controlador)
    # Estos son ejemplos - deben ajustarse según el mapa real de registros
    MODBUS_REGISTERS = {
        # Temperaturas (registros holding, escala 0.1°C)
        'temp_camara': {'address': 0, 'scale': 0.1, 'unit': '°C'},
        'temp_descongelacion': {'address': 1, 'scale': 0.1, 'unit': '°C'},
        'temp_producto': {'address': 2, 'scale': 0.1, 'unit': '°C'},
        
        # Humedad (registro holding, escala 0.1%)
        'humedad': {'address': 3, 'scale': 0.1, 'unit': '%'},
        
        # Presiones (registros holding, escala 0.01 bar)
        'presion_baja': {'address': 4, 'scale': 0.01, 'unit': 'bar'},
        'presion_alta': {'address': 5, 'scale': 0.01, 'unit': 'bar'},
        
        # Estados digitales (coils o discrete inputs)
        'compresor_estado': {'address': 0, 'type': 'coil'},
        'ventilador_estado': {'address': 1, 'type': 'coil'},
        'puerta_abierta': {'address': 2, 'type': 'coil'},
        
        # Programa y fase (registros holding)
        'programa_activo': {'address': 10, 'type': 'int'},
        'fase_actual': {'address': 11, 'type': 'int'},
        'modo_funcionamiento': {'address': 12, 'type': 'int'},
        
        # Alarmas (registros holding - bitfield)
        'alarmas_registro': {'address': 20, 'type': 'int'},
    }
    
    # Mapeo de modos de funcionamiento
    MODOS_FUNCIONAMIENTO = {
        0: 'Manual',
        1: 'Preparación de cámara',
        2: 'Enfriamiento profundo',
        3: 'Conservación',
        4: 'Pre-fermentación',
        5: 'Fermentación',
        6: 'Dormilón',
    }
    
    # Mapeo de alarmas según el PDF
    ALARMAS = {
        0: {'nombre': 'Sonda de cámara', 'critica': True},
        1: {'nombre': 'Sonda de descongelación', 'critica': True},
        2: {'nombre': 'Sonda de humedad', 'critica': True},
        3: {'nombre': 'Transductor de baja presión', 'critica': True},
        4: {'nombre': 'Transductor de alta presión', 'critica': True},
        5: {'nombre': 'Baja presión', 'critica': True},
        6: {'nombre': 'Alta presión', 'critica': True},
        7: {'nombre': 'Interruptor de baja presión', 'critica': True},
        8: {'nombre': 'Interruptor de alta presión', 'critica': True},
        9: {'nombre': 'Protector del compresor', 'critica': True},
        10: {'nombre': 'Puerta abierta', 'critica': False},
        11: {'nombre': 'Fallo de alimentación', 'critica': True},
        12: {'nombre': 'Errores de datos', 'critica': True},
        13: {'nombre': 'Temperatura demasiado alta', 'critica': True},
        14: {'nombre': 'Temperatura demasiado baja', 'critica': True},
        15: {'nombre': 'Alarma de intercomunicación de placas', 'critica': True},
    }
