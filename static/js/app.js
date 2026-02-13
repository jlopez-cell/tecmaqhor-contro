// Conexión WebSocket
const socket = io();

// Estado de la aplicación
let lastUpdateTime = null;
let connectionStatus = false;

// Elementos del DOM
const elements = {
    connectionStatus: document.getElementById('connection-status'),
    lastUpdate: document.getElementById('last-update'),
    tempCamara: document.getElementById('temp-camara'),
    tempProducto: document.getElementById('temp-producto'),
    humedad: document.getElementById('humedad'),
    presionBaja: document.getElementById('presion-baja'),
    presionAlta: document.getElementById('presion-alta'),
    modoNombre: document.getElementById('modo-nombre'),
    programaActivo: document.getElementById('programa-activo'),
    faseActual: document.getElementById('fase-actual'),
    compresorEstado: document.getElementById('compresor-estado'),
    compresorCard: document.getElementById('compresor-card'),
    ventiladorEstado: document.getElementById('ventilador-estado'),
    ventiladorCard: document.getElementById('ventilador-card'),
    puertaEstado: document.getElementById('puerta-estado'),
    puertaCard: document.getElementById('puerta-card'),
    alarmCount: document.getElementById('alarm-count'),
    alarmsContainer: document.getElementById('alarms-container')
};

// Formatear número con decimales
function formatNumber(value, decimals = 1) {
    if (value === null || value === undefined || isNaN(value)) {
        return '--';
    }
    return Number(value).toFixed(decimals);
}

// Formatear tiempo
function formatTime(timestamp) {
    if (!timestamp) return '--:--:--';
    const date = new Date(timestamp * 1000);
    return date.toLocaleTimeString('es-ES');
}

// Actualizar estado de conexión
function updateConnectionStatus(connected) {
    connectionStatus = connected;
    if (connected) {
        elements.connectionStatus.textContent = 'Conectado';
        elements.connectionStatus.className = 'status-badge connected';
    } else {
        elements.connectionStatus.textContent = 'Desconectado';
        elements.connectionStatus.className = 'status-badge disconnected pulse';
    }
}

// Actualizar sensores
function updateSensors(sensores) {
    if (sensores.temp_camara) {
        elements.tempCamara.textContent = formatNumber(sensores.temp_camara.valor);
    }
    if (sensores.temp_producto) {
        elements.tempProducto.textContent = formatNumber(sensores.temp_producto.valor);
    }
    if (sensores.humedad) {
        elements.humedad.textContent = formatNumber(sensores.humedad.valor);
    }
    if (sensores.presion_baja) {
        elements.presionBaja.textContent = formatNumber(sensores.presion_baja.valor, 2);
    }
    if (sensores.presion_alta) {
        elements.presionAlta.textContent = formatNumber(sensores.presion_alta.valor, 2);
    }
}

// Actualizar programa
function updateProgram(programa) {
    if (programa.modo_nombre) {
        elements.modoNombre.textContent = programa.modo_nombre;
    }
    if (programa.programa_activo !== undefined) {
        elements.programaActivo.textContent = programa.programa_activo;
    }
    if (programa.fase_actual !== undefined) {
        elements.faseActual.textContent = programa.fase_actual;
    }
}

// Actualizar estados
function updateStates(estados) {
    // Compresor
    if (estados.compresor_estado !== undefined) {
        const active = estados.compresor_estado;
        elements.compresorEstado.textContent = active ? 'ON' : 'OFF';
        elements.compresorCard.className = active ? 'state-card active' : 'state-card';
    }
    
    // Ventilador
    if (estados.ventilador_estado !== undefined) {
        const active = estados.ventilador_estado;
        elements.ventiladorEstado.textContent = active ? 'ON' : 'OFF';
        elements.ventiladorCard.className = active ? 'state-card active' : 'state-card';
    }
    
    // Puerta
    if (estados.puerta_abierta !== undefined) {
        const open = estados.puerta_abierta;
        elements.puertaEstado.textContent = open ? 'ABIERTA' : 'CERRADA';
        elements.puertaCard.className = open ? 'state-card active' : 'state-card';
    }
}

// Actualizar alarmas
function updateAlarms(alarmasActivas, alarmStatus) {
    // Actualizar contador
    const count = alarmStatus?.count || alarmasActivas?.length || 0;
    elements.alarmCount.textContent = count;
    
    // Limpiar contenedor
    elements.alarmsContainer.innerHTML = '';
    
    if (count === 0) {
        elements.alarmsContainer.innerHTML = '<div class="no-alarms">No hay alarmas activas</div>';
        return;
    }
    
    // Mostrar alarmas
    alarmasActivas.forEach(alarma => {
        const alarmDiv = document.createElement('div');
        alarmDiv.className = `alarm-item ${alarma.critica ? 'critical' : 'warning'} slide-in`;
        
        const icon = alarma.critica ? '🚨' : '⚠️';
        const time = new Date(alarma.timestamp * 1000).toLocaleString('es-ES');
        
        alarmDiv.innerHTML = `
            <div class="alarm-icon">${icon}</div>
            <div class="alarm-info">
                <div class="alarm-name">${alarma.nombre}</div>
                <div class="alarm-time">${time}</div>
            </div>
        `;
        
        elements.alarmsContainer.appendChild(alarmDiv);
    });
}

// Procesar actualización de datos
function processDataUpdate(data) {
    // Actualizar estado de conexión
    updateConnectionStatus(data.connected);
    
    // Actualizar timestamp
    if (data.timestamp) {
        lastUpdateTime = data.timestamp;
        elements.lastUpdate.textContent = formatTime(data.timestamp);
    }
    
    // Actualizar sensores
    if (data.sensores) {
        updateSensors(data.sensores);
    }
    
    // Actualizar programa
    if (data.programa) {
        updateProgram(data.programa);
    }
    
    // Actualizar estados
    if (data.estados) {
        updateStates(data.estados);
    }
    
    // Actualizar alarmas
    if (data.alarmas_activas !== undefined) {
        updateAlarms(data.alarmas_activas, data.alarm_status);
    }
}

// Eventos WebSocket
socket.on('connect', () => {
    console.log('Conectado al servidor WebSocket');
    socket.emit('request_data');
});

socket.on('disconnect', () => {
    console.log('Desconectado del servidor WebSocket');
    updateConnectionStatus(false);
});

socket.on('data_update', (data) => {
    processDataUpdate(data);
});

// Actualizar reloj cada segundo
setInterval(() => {
    if (lastUpdateTime) {
        elements.lastUpdate.textContent = formatTime(lastUpdateTime);
    }
}, 1000);

// Solicitar datos iniciales al cargar
window.addEventListener('load', () => {
    fetch('/api/data')
        .then(response => response.json())
        .then(data => {
            processDataUpdate(data);
        })
        .catch(error => {
            console.error('Error al cargar datos iniciales:', error);
        });
});
