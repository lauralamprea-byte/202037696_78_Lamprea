"""
Módulo Optimizado para el Control de Posicionamiento de Servomotores.
Cumple con el estándar PEP 8 y elimina conversiones redundantes de tipo de dato.
Curso: Lenguajes Interpretados - UNAD
Desarrollado por: Laura Ximena Lamprea Rico
"""

# Constante global con los ángulos simulados del eje del robot
ANGULOS_EJE_ROBOT = [45.5, 90.2, 12.3, 179.9] * 4000


def procesar_coordenadas_servo() -> list:
    """Procesa los ángulos de los servomotores convirtiéndolos a valores enteros

    de forma directa y eficiente para reducir el consumo de ciclos de CPU.
    """
    # Optimización: int() trunca directamente el flotante a entero sin requerir strings ni split
    return [int(angulo) for angulo in ANGULOS_EJE_ROBOT]


if __name__ == "__main__":
    print("=== PROCESAMIENTO OPTIMIZADO DE SERVOMOTORES ===")
    resultados = procesar_coordenadas_servo()
    print(f"Total de coordenadas procesadas: {len(resultados)}")
    print(f"Primeros 5 resultados enteros: {resultados[:5]}")
