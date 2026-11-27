# Distribución uniforme U(0,1): generar la muestra y sus valores teóricos


def generar_uniformes(generador, n):
    # Algoritmo 1: n números pseudoaleatorios entre 0 y 1
    return [generador.siguiente() for _ in range(n)]


def densidad(x):
    # f(u) = 1 si 0 <= u <= 1, y 0 en otro caso
    return 1.0 if 0 <= x <= 1 else 0.0


def media_teorica():
    return 0.5


def varianza_teorica():
    return 1 / 12
