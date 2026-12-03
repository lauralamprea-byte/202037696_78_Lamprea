"""
Módulo de Mapeo de Registros y Consulta Segura - Sensor MPU6050.
Curso: Lenguajes Interpretados - UNAD
Desarrollado por: Laura Ximena Lamprea Rico
"""

# Mapa de registros estructurado y limpio bajo estándar PEP 8
REGISTRO_MPU = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x00,
        "sampling_rate": 100
    }
}

MAX_INTENTOS = 3
intentos = 0

print("=== SISTEMA DE CONSULTA DE REGISTROS MPU6050 ===")

while intentos < MAX_INTENTOS:
    direccion = input("\nIngrese la dirección hexadecimal del registro (ej. 0x3B) o 'salir': ").strip()
    
    if direccion.lower() == 'salir':
        print("Consulta finalizada por el usuario.")
        break
        
    info_registro = REGISTRO_MPU.get(direccion)
    
    if info_registro:
        print(f"\n[+] Registro encontrado en {direccion}:")
        print(f"  - Nombre del registro: {info_registro['register_name']}")
        print(f"  - Máscara de bits: {hex(info_registro['bit_mask'])}")
        print(f"  - Tasa de muestreo: {info_registro['sampling_rate']} Hz")
    else:
        intentos += 1
        print(f"[!] ERROR: La dirección '{direccion}' no existe en el mapa de memoria.")
        print(f"Intentos fallidos: {intentos}/{MAX_INTENTOS}")

if intentos >= MAX_INTENTOS:
    print("\n[ALERT] Se alcanzó el límite máximo de consultas fallidas. Proceso finalizado.")
