"""
Script de prueba para verificar la conexión Modbus
"""
import sys
from modbus_client import ModbusClient
from config import Config

def test_connection():
    """Probar conexión Modbus"""
    print("=" * 60)
    print("Prueba de Conexión Modbus TCP")
    print("=" * 60)
    print(f"Host: {Config.MODBUS_HOST}")
    print(f"Puerto: {Config.MODBUS_PORT}")
    print(f"Timeout: {Config.MODBUS_TIMEOUT}s")
    print("-" * 60)
    
    client = ModbusClient()
    
    print("\n1. Intentando conectar...")
    if client.connect():
        print("✓ Conexión exitosa")
    else:
        print("✗ Error de conexión")
        print(f"  Error: {client.last_error}")
        return False
    
    print("\n2. Probando lectura de registros...")
    
    # Probar lectura de algunos registros comunes
    test_registers = [
        ('temp_camara', Config.MODBUS_REGISTERS.get('temp_camara')),
        ('humedad', Config.MODBUS_REGISTERS.get('humedad')),
        ('programa_activo', Config.MODBUS_REGISTERS.get('programa_activo')),
    ]
    
    for name, config in test_registers:
        if config:
            address = config.get('address')
            print(f"\n   Probando {name} (dirección {address})...")
            registers = client.read_holding_register(address)
            if registers is not None:
                value = registers[0]
                scale = config.get('scale', 1)
                final_value = value * scale
                print(f"   ✓ Valor leído: {value} (raw) = {final_value} {config.get('unit', '')}")
            else:
                print(f"   ✗ Error al leer registro")
    
    print("\n3. Probando lectura de coils...")
    test_coils = [
        ('compresor_estado', Config.MODBUS_REGISTERS.get('compresor_estado')),
    ]
    
    for name, config in test_coils:
        if config:
            address = config.get('address')
            print(f"\n   Probando {name} (dirección {address})...")
            value = client.read_coil(address)
            if value is not None:
                print(f"   ✓ Valor leído: {value} ({'ON' if value else 'OFF'})")
            else:
                print(f"   ✗ Error al leer coil")
    
    print("\n4. Probando lectura completa de datos...")
    data = client.read_all_data()
    if data:
        print(f"✓ Datos leídos correctamente")
        print(f"  Sensores: {len(data.get('sensores', {}))}")
        print(f"  Estados: {len(data.get('estados', {}))}")
        print(f"  Programa: {len(data.get('programa', {}))}")
        print(f"  Alarmas: {len(data.get('alarmas', []))}")
    else:
        print("✗ Error al leer datos completos")
    
    client.disconnect()
    print("\n" + "=" * 60)
    print("Prueba completada")
    print("=" * 60)
    
    return True

if __name__ == '__main__':
    try:
        success = test_connection()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nPrueba interrumpida por el usuario")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nError inesperado: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
