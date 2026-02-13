"""
Aplicación principal Flask para el sistema de control de cámaras de fermentación
"""
import logging
import time
import threading
from flask import Flask, render_template, jsonify
from flask_cors import CORS
from flask_socketio import SocketIO, emit
from modbus_client import ModbusClient
from tts_engine import TTSEngine
from alarm_manager import AlarmManager
from config import Config

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/app.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Crear aplicación Flask
app = Flask(__name__)
app.config['SECRET_KEY'] = 'tecmaqhor-fermentacion-control-2026'
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Inicializar componentes
modbus_client = ModbusClient()
tts_engine = TTSEngine()
alarm_manager = AlarmManager(tts_engine)

# Variables globales
data_thread = None
running = False
last_data = {}

def read_modbus_data():
    """Función que lee datos Modbus en bucle"""
    global last_data, running
    
    while running:
        try:
            # Leer datos del controlador
            data = modbus_client.read_all_data()
            
            # Actualizar alarmas
            alarm_status = alarm_manager.update_alarms(data.get('alarmas', []))
            data['alarm_status'] = alarm_status
            
            # Añadir información de alarmas activas
            data['alarmas_activas'] = alarm_manager.get_active_alarms_info()
            
            # Guardar última lectura
            last_data = data
            
            # Enviar por WebSocket a todos los clientes conectados
            socketio.emit('data_update', data)
            
            # Log periódico
            if data.get('connected'):
                logger.debug(f"Datos leídos: Temp cámara={data.get('sensores', {}).get('temp_camara', {}).get('valor', 'N/A')}°C")
            
        except Exception as e:
            logger.error(f"Error en lectura Modbus: {e}")
            last_data = {
                'timestamp': time.time(),
                'connected': False,
                'error': str(e),
                'sensores': {},
                'estados': {},
                'programa': {},
                'alarmas': [],
                'alarm_status': {'active': [], 'count': 0, 'critical_count': 0}
            }
        
        time.sleep(Config.UPDATE_INTERVAL)

@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    """Endpoint REST para obtener datos actuales"""
    return jsonify(last_data)

@app.route('/api/alarms')
def get_alarms():
    """Endpoint REST para obtener alarmas"""
    return jsonify({
        'active': alarm_manager.get_active_alarms_info(),
        'history': alarm_manager.get_alarm_history(limit=20)
    })

@app.route('/api/status')
def get_status():
    """Endpoint REST para obtener estado del sistema"""
    return jsonify({
        'modbus_connected': modbus_client.connected,
        'modbus_error': modbus_client.last_error,
        'tts_enabled': tts_engine.enabled,
        'update_interval': Config.UPDATE_INTERVAL,
        'timestamp': time.time()
    })

@socketio.on('connect')
def handle_connect():
    """Manejar conexión de cliente WebSocket"""
    logger.info("Cliente WebSocket conectado")
    emit('data_update', last_data)

@socketio.on('disconnect')
def handle_disconnect():
    """Manejar desconexión de cliente WebSocket"""
    logger.info("Cliente WebSocket desconectado")

@socketio.on('request_data')
def handle_request_data():
    """Manejar solicitud de datos desde cliente"""
    emit('data_update', last_data)

def start_data_thread():
    """Iniciar thread de lectura de datos"""
    global data_thread, running
    
    if data_thread and data_thread.is_alive():
        return
    
    running = True
    data_thread = threading.Thread(target=read_modbus_data, daemon=True)
    data_thread.start()
    logger.info("Thread de lectura Modbus iniciado")

def stop_data_thread():
    """Detener thread de lectura de datos"""
    global running
    running = False
    if data_thread:
        data_thread.join(timeout=2)
    logger.info("Thread de lectura Modbus detenido")

def initialize():
    """Inicializar sistema"""
    # Crear directorio de logs si no existe
    import os
    os.makedirs('logs', exist_ok=True)
    
    # Conectar Modbus
    modbus_client.connect()
    
    # Iniciar thread de lectura
    start_data_thread()
    
    logger.info("Sistema inicializado")

if __name__ == '__main__':
    try:
        # Inicializar antes de iniciar servidor
        initialize()
        
        logger.info(f"Iniciando servidor Flask en {Config.FLASK_HOST}:{Config.FLASK_PORT}")
        socketio.run(
            app,
            host=Config.FLASK_HOST,
            port=Config.FLASK_PORT,
            debug=Config.DEBUG,
            allow_unsafe_werkzeug=True
        )
    except KeyboardInterrupt:
        logger.info("Deteniendo servidor...")
    finally:
        stop_data_thread()
        modbus_client.disconnect()
        tts_engine.stop()
        logger.info("Sistema detenido")
