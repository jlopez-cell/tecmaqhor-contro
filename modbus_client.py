"""
Cliente Modbus TCP para comunicación con el controlador de cámara de fermentación
"""
import logging
from pymodbus.client import ModbusTcpClient
from pymodbus.exceptions import ModbusException
import time
from config import Config

logger = logging.getLogger(__name__)

class ModbusClient:
    """Cliente Modbus TCP para lectura de datos del controlador"""
    
    def __init__(self):
        self.client = None
        self.connected = False
        self.last_error = None
        
    def connect(self):
        """Conectar al controlador Modbus"""
        try:
            self.client = ModbusTcpClient(
                host=Config.MODBUS_HOST,
                port=Config.MODBUS_PORT,
                timeout=Config.MODBUS_TIMEOUT
            )
            self.connected = self.client.connect()
            if self.connected:
                logger.info(f"Conectado a Modbus TCP en {Config.MODBUS_HOST}:{Config.MODBUS_PORT}")
            else:
                logger.error(f"No se pudo conectar a Modbus TCP en {Config.MODBUS_HOST}:{Config.MODBUS_PORT}")
                self.last_error = "Error de conexión Modbus"
            return self.connected
        except Exception as e:
            logger.error(f"Error al conectar Modbus: {e}")
            self.last_error = str(e)
            self.connected = False
            return False
    
    def disconnect(self):
        """Desconectar del controlador Modbus"""
        if self.client:
            self.client.close()
            self.connected = False
            logger.info("Desconectado de Modbus TCP")
    
    def read_holding_register(self, address, count=1):
        """Leer registros holding"""
        if not self.connected:
            if not self.connect():
                return None
        
        try:
            result = self.client.read_holding_registers(address, count, slave=1)
            if result.isError():
                logger.error(f"Error al leer registro {address}: {result}")
                return None
            return result.registers
        except ModbusException as e:
            logger.error(f"Excepción Modbus al leer registro {address}: {e}")
            self.last_error = str(e)
            return None
        except Exception as e:
            logger.error(f"Error inesperado al leer registro {address}: {e}")
            self.last_error = str(e)
            return None
    
    def read_coil(self, address):
        """Leer un coil (estado digital)"""
        if not self.connected:
            if not self.connect():
                return None
        
        try:
            result = self.client.read_coils(address, 1, slave=1)
            if result.isError():
                logger.error(f"Error al leer coil {address}: {result}")
                return None
            return result.bits[0] if result.bits else None
        except ModbusException as e:
            logger.error(f"Excepción Modbus al leer coil {address}: {e}")
            self.last_error = str(e)
            return None
        except Exception as e:
            logger.error(f"Error inesperado al leer coil {address}: {e}")
            self.last_error = str(e)
            return None
    
    def read_all_data(self):
        """Leer todos los datos del sistema según la configuración"""
        data = {
            'timestamp': time.time(),
            'connected': self.connected,
            'error': self.last_error,
            'sensores': {},
            'estados': {},
            'programa': {},
            'alarmas': []
        }
        
        if not self.connected:
            if not self.connect():
                return data
        
        # Leer temperaturas
        for sensor_name, config in Config.MODBUS_REGISTERS.items():
            if 'temp' in sensor_name or sensor_name == 'humedad' or 'presion' in sensor_name:
                registers = self.read_holding_register(config['address'])
                if registers is not None:
                    value = registers[0] * config.get('scale', 1)
                    data['sensores'][sensor_name] = {
                        'valor': round(value, 2),
                        'unidad': config.get('unit', '')
                    }
            
            elif sensor_name in ['compresor_estado', 'ventilador_estado', 'puerta_abierta']:
                value = self.read_coil(config['address'])
                if value is not None:
                    data['estados'][sensor_name] = bool(value)
            
            elif sensor_name in ['programa_activo', 'fase_actual', 'modo_funcionamiento']:
                registers = self.read_holding_register(config['address'])
                if registers is not None:
                    data['programa'][sensor_name] = registers[0]
            
            elif sensor_name == 'alarmas_registro':
                registers = self.read_holding_register(config['address'])
                if registers is not None:
                    alarmas_value = registers[0]
                    # Decodificar bitfield de alarmas
                    for bit in range(16):
                        if alarmas_value & (1 << bit):
                            if bit in Config.ALARMAS:
                                alarma_info = Config.ALARMAS[bit].copy()
                                alarma_info['bit'] = bit
                                data['alarmas'].append(alarma_info)
        
        # Añadir nombre del modo de funcionamiento
        if 'modo_funcionamiento' in data['programa']:
            modo_id = data['programa']['modo_funcionamiento']
            data['programa']['modo_nombre'] = Config.MODOS_FUNCIONAMIENTO.get(modo_id, 'Desconocido')
        
        return data
    
    def __enter__(self):
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()
