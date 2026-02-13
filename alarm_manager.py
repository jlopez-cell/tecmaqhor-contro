"""
Gestor de alarmas del sistema
"""
import logging
import time
from typing import List, Dict, Set
from config import Config

logger = logging.getLogger(__name__)

class AlarmManager:
    """Gestor de alarmas con seguimiento de estado y notificaciones"""
    
    def __init__(self, tts_engine=None):
        self.active_alarms: Set[int] = set()
        self.alarm_history: List[Dict] = []
        self.tts_engine = tts_engine
        self.last_alarm_check = {}
    
    def update_alarms(self, alarmas_list: List[Dict]):
        """Actualizar estado de alarmas desde datos Modbus"""
        current_alarm_bits = {alarma['bit'] for alarma in alarmas_list}
        
        # Detectar nuevas alarmas
        new_alarms = current_alarm_bits - self.active_alarms
        
        # Detectar alarmas resueltas
        resolved_alarms = self.active_alarms - current_alarm_bits
        
        # Actualizar alarmas activas
        self.active_alarms = current_alarm_bits
        
        # Procesar nuevas alarmas
        for bit in new_alarms:
            alarma_info = next((a for a in alarmas_list if a['bit'] == bit), None)
            if alarma_info:
                self._register_new_alarm(bit, alarma_info)
        
        # Procesar alarmas resueltas
        for bit in resolved_alarms:
            self._register_resolved_alarm(bit)
        
        return {
            'active': list(self.active_alarms),
            'new': list(new_alarms),
            'resolved': list(resolved_alarms),
            'count': len(self.active_alarms),
            'critical_count': sum(1 for bit in self.active_alarms 
                                 if Config.ALARMAS.get(bit, {}).get('critica', False))
        }
    
    def _register_new_alarm(self, bit: int, alarma_info: Dict):
        """Registrar una nueva alarma"""
        timestamp = time.time()
        alarm_record = {
            'bit': bit,
            'nombre': alarma_info.get('nombre', f'Alarma {bit}'),
            'critica': alarma_info.get('critica', False),
            'timestamp': timestamp,
            'resolved': False
        }
        
        self.alarm_history.append(alarm_record)
        self.last_alarm_check[bit] = timestamp
        
        logger.warning(f"Nueva alarma: {alarm_record['nombre']} (Bit {bit}, Crítica: {alarm_record['critica']})")
        
        # Anunciar por voz si hay TTS disponible
        if self.tts_engine:
            self.tts_engine.announce_alarm(
                alarm_record['nombre'],
                critical=alarm_record['critica']
            )
    
    def _register_resolved_alarm(self, bit: int):
        """Registrar resolución de una alarma"""
        # Marcar como resuelta en el historial
        for alarm in reversed(self.alarm_history):
            if alarm['bit'] == bit and not alarm.get('resolved', False):
                alarm['resolved'] = True
                alarm['resolved_timestamp'] = time.time()
                logger.info(f"Alarma resuelta: {alarm['nombre']} (Bit {bit})")
                break
        
        if bit in self.last_alarm_check:
            del self.last_alarm_check[bit]
    
    def get_active_alarms_info(self) -> List[Dict]:
        """Obtener información de alarmas activas"""
        active_info = []
        for bit in self.active_alarms:
            if bit in Config.ALARMAS:
                alarma_config = Config.ALARMAS[bit]
                active_info.append({
                    'bit': bit,
                    'nombre': alarma_config['nombre'],
                    'critica': alarma_config['critica'],
                    'timestamp': self.last_alarm_check.get(bit, time.time())
                })
        return active_info
    
    def get_alarm_history(self, limit: int = 50) -> List[Dict]:
        """Obtener historial de alarmas"""
        return self.alarm_history[-limit:]
    
    def clear_history(self):
        """Limpiar historial de alarmas"""
        self.alarm_history = []
        logger.info("Historial de alarmas limpiado")
