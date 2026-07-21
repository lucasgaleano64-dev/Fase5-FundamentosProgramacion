# ======================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final
# Problema 1
# Autor: Lucas Galeano
# ======================================================

# Función para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# Matriz de datos
# Formato: [ID Cliente, Duración (segundos), Eventos Clics]

sesiones = [
    ["C001", 250, 12],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 190, 9],
    ["C005", 70, 2]
]

print("=" * 65)
print("      INFORME DE CLASIFICACIÓN DE COMPROMISO")
print("=" * 65)

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"ID Cliente     : {id_cliente}")
    print(f"Duración       : {duracion} segundos")
    print(f"Cantidad Clics : {clics}")
    print(f"Compromiso     : {clasificacion}")
    print("-" * 65)

print("Proceso finalizado correctamente.")

# Mantener la ventana abierta
input("\nPresiona Enter para salir...")