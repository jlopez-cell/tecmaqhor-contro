# Configuración de Registros Modbus

Este documento explica cómo configurar los registros Modbus según la documentación de tu controlador específico.

## Ubicación de la Configuración

Los registros Modbus se configuran en el archivo `config.py`, en el diccionario `MODBUS_REGISTERS`.

## Estructura de un Registro

```python
'nombre_sensor': {
    'address': 0,        # Dirección del registro (0-65535)
    'scale': 0.1,        # Factor de escala (opcional, default: 1)
    'unit': '°C',        # Unidad de medida (opcional)
    'type': 'holding'    # Tipo: 'holding', 'coil', 'discrete', 'input'
}
```

## Tipos de Registros

### Registros Holding (Holding Registers)
Usados para valores numéricos como temperaturas, humedad, presiones:
```python
'temp_camara': {
    'address': 0,
    'scale': 0.1,  # Si el valor viene en décimas de grado
    'unit': '°C'
}
```

### Coils (Coils)
Usados para estados digitales ON/OFF:
```python
'compresor_estado': {
    'address': 0,
    'type': 'coil'
}
```

### Discrete Inputs
Usados para entradas digitales de solo lectura:
```python
'puerta_abierta': {
    'address': 2,
    'type': 'coil'  # También puede ser 'discrete'
}
```

## Cómo Obtener los Valores Correctos

1. **Consulta la documentación del controlador**: Busca el mapa de registros Modbus
2. **Verifica el tipo de registro**: Holding, Coil, Discrete Input, Input Register
3. **Identifica la escala**: Algunos valores vienen multiplicados (ej: temperatura en décimas)
4. **Confirma la unidad esclavo**: Generalmente es 1, pero puede variar

## Ejemplo de Configuración

Si tu controlador tiene:
- Temperatura cámara en registro holding 100, escala 0.1°C
- Humedad en registro holding 101, escala 0.1%
- Compresor ON/OFF en coil 0

La configuración sería:

```python
MODBUS_REGISTERS = {
    'temp_camara': {'address': 100, 'scale': 0.1, 'unit': '°C'},
    'humedad': {'address': 101, 'scale': 0.1, 'unit': '%'},
    'compresor_estado': {'address': 0, 'type': 'coil'},
}
```

## Alarmas

Las alarmas se leen como un bitfield desde un registro holding. Cada bit representa una alarma diferente.

Si las alarmas están en el registro holding 200, configura:

```python
'alarmas_registro': {'address': 200, 'type': 'int'}
```

El sistema interpretará automáticamente cada bit según el mapeo definido en `Config.ALARMAS`.

## Pruebas

Una vez configurados los registros:

1. Verifica la conexión Modbus en la configuración `.env`
2. Inicia el servidor: `python app.py`
3. Revisa los logs en `logs/app.log` para ver errores de lectura
4. Verifica los valores en la interfaz web

## Solución de Problemas

- **Error de conexión**: Verifica IP y puerto en `.env`
- **Valores incorrectos**: Revisa la dirección y escala del registro
- **Valores nulos**: Verifica que el tipo de registro sea correcto (holding vs coil)
- **Alarmas no detectadas**: Verifica el registro de alarmas y el mapeo de bits
