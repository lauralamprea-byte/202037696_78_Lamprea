"""
Módulo de Control de Flujo en Destiladora de Bioetanol (Sensor Turck FCMI).
Curso: Lenguajes Interpretados - UNAD
Desarrollado por: Laura Ximena Lamprea Rico
"""

# Caudal inicial de prueba en L/min
caudal = 10.0

print("=== INICIO DE CONTROL DE FLUJO - DESTILADORA DE BIOETANOL ===")
for ciclo in range(50):
    if caudal > 25:
        print(f"Ciclo {ciclo + 1:02d} | Caudal: {caudal:.1f} L/min | VALIDACIÓN: Lote descartado por turbulencia")
        break
    if caudal < 12:
        print(f"Ciclo {ciclo + 1:02d} | Caudal: {caudal:.1f} L/min | Ajuste: Abriendo electroválvula de entrada")
        caudal += 1.5
    elif 12 <= caudal <= 18:
        print(f"Ciclo {ciclo + 1:02d} | Caudal: {caudal:.1f} L/min | Ajuste: Caudal de destilación en zona óptima")
        caudal += 0.1
    else:
        print(f"Ciclo {ciclo + 1:02d} | Caudal: {caudal:.1f} L/min | Ajuste: Cerrando compuerta por exceso de flujo")
        caudal -= 2.0

print("=== PROCESO DE CONTROL FINALIZADO ===")
