# Histograma: cuenta cuántos datos caen en cada intervalo (todos de igual ancho)


class Histograma:

    def __init__(self, limites, frecuencias, total):
        self.limites = limites              # bordes de los intervalos (intervalos + 1 valores)
        self.frecuencias = frecuencias      # cuántos datos hay en cada intervalo
        self.total = total                  # total de datos de la muestra
        self.ancho = limites[1] - limites[0]

    # Densidad = frecuencia / (total · ancho): así el área total es 1 y se puede
    # comparar con la función de densidad teórica
    def densidades(self):
        return [f / (self.total * self.ancho) for f in self.frecuencias]


def construir_histograma(datos, intervalos, minimo, maximo):
    if maximo <= minimo:
        maximo = minimo + 1                 # evita ancho cero si todos los datos son iguales
    ancho = (maximo - minimo) / intervalos
    frecuencias = [0] * intervalos
    for x in datos:
        if minimo <= x <= maximo:
            i = min(int((x - minimo) / ancho), intervalos - 1)     # el máximo cae en el último
            frecuencias[i] += 1
    limites = [minimo + i * ancho for i in range(intervalos + 1)]
    return Histograma(limites, frecuencias, len(datos))
