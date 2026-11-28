# Algoritmo de aceptación-rechazo de Von Neumann


class Resultado:

    def __init__(self, problema, n, aceptados, banderas, candidatos, uniformes):
        self.problema = problema
        self.n = n                          # candidatos generados (NG)
        self.aceptados = aceptados          # valores X aceptados
        self.banderas = banderas            # banderas[i] = 1 si el candidato i fue aceptado, 0 si no
        self.candidatos = candidatos        # todos los X generados (solo si se pidió conservarlos)
        self.uniformes = uniformes          # todos los U generados (solo si se pidió conservarlos)

    def cantidad_aceptados(self):
        return len(self.aceptados)

    def cantidad_rechazados(self):
        return self.n - len(self.aceptados)

    # E = (NA / NG) * 100
    def eficiencia(self):
        return len(self.aceptados) / self.n * 100


def simular(problema, n, generador, conservar_puntos=False):
    aceptados = []
    banderas = bytearray(n)
    candidatos = []
    uniformes = []
    for i in range(n):
        x = problema.generar(generador)                 # 5.1 candidato X con la propuesta g
        u = generador.siguiente()                       # 5.2 U uniforme entre 0 y 1
        r = problema.probabilidad_aceptacion(x)         # 5.3 a 5.5 R = f(X) / (M·g(X))
        if u <= r:                                      # 5.6 criterio de aceptación
            aceptados.append(x)
            banderas[i] = 1
        if conservar_puntos:
            candidatos.append(x)
            uniformes.append(u)
    return Resultado(problema, n, aceptados, banderas,
                     candidatos if conservar_puntos else None,
                     uniformes if conservar_puntos else None)
