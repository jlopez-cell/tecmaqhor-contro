"""
Motor de Text-to-Speech local para avisos por voz
"""
import logging
import threading
import queue
from config import Config

logger = logging.getLogger(__name__)

class TTSEngine:
    """Motor de síntesis de voz local"""
    
    def __init__(self):
        self.enabled = Config.TTS_ENABLED
        self.engine = None
        self.queue = queue.Queue()
        self.worker_thread = None
        self.running = False
        
        if self.enabled:
            try:
                import pyttsx3
                self.engine = pyttsx3.init()
                self.engine.setProperty('rate', Config.TTS_RATE)
                self.engine.setProperty('volume', Config.TTS_VOLUME)
                
                # Configurar idioma si está disponible
                voices = self.engine.getProperty('voices')
                if voices:
                    # Buscar voz en español
                    for voice in voices:
                        if Config.TTS_LANGUAGE in voice.id.lower() or 'spanish' in voice.name.lower():
                            self.engine.setProperty('voice', voice.id)
                            break
                
                logger.info("Motor TTS inicializado correctamente")
            except Exception as e:
                logger.error(f"Error al inicializar TTS: {e}")
                self.enabled = False
                self.engine = None
    
    def speak(self, text, priority=False):
        """Reproducir texto por voz"""
        if not self.enabled or not self.engine:
            logger.debug(f"TTS deshabilitado, mensaje: {text}")
            return
        
        try:
            if priority:
                # Si es prioridad alta, limpiar cola y reproducir inmediatamente
                while not self.queue.empty():
                    try:
                        self.queue.get_nowait()
                    except queue.Empty:
                        break
            
            self.queue.put(text)
            
            # Iniciar worker thread si no está corriendo
            if not self.running:
                self.start_worker()
        except Exception as e:
            logger.error(f"Error al añadir mensaje a cola TTS: {e}")
    
    def start_worker(self):
        """Iniciar thread worker para procesar cola de mensajes"""
        if self.running:
            return
        
        self.running = True
        self.worker_thread = threading.Thread(target=self._worker, daemon=True)
        self.worker_thread.start()
    
    def _worker(self):
        """Worker thread que procesa la cola de mensajes TTS"""
        while self.running:
            try:
                text = self.queue.get(timeout=1)
                if self.engine:
                    self.engine.say(text)
                    self.engine.runAndWait()
                self.queue.task_done()
            except queue.Empty:
                continue
            except Exception as e:
                logger.error(f"Error en worker TTS: {e}")
    
    def stop(self):
        """Detener el motor TTS"""
        self.running = False
        if self.worker_thread:
            self.worker_thread.join(timeout=2)
    
    def announce_alarm(self, alarm_name, critical=False):
        """Anunciar una alarma por voz"""
        if critical:
            message = f"¡Alerta crítica! {alarm_name}"
        else:
            message = f"Aviso: {alarm_name}"
        self.speak(message, priority=critical)
    
    def announce_status_change(self, status_name, value):
        """Anunciar cambio de estado"""
        message = f"{status_name}: {value}"
        self.speak(message, priority=False)
    
    def announce_program_change(self, program_name, phase_name=None):
        """Anunciar cambio de programa o fase"""
        if phase_name:
            message = f"Programa {program_name}, fase {phase_name}"
        else:
            message = f"Programa {program_name}"
        self.speak(message, priority=False)
