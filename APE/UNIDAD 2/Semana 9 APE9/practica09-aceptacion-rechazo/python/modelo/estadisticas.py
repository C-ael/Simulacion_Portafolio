# Medidas de una simulación: eficiencia, media, varianza y bondad de ajuste
import math


def media(datos):
    return sum(datos) / len(datos)


# Varianza poblacional (se divide entre N)
def varianza(datos):
    m = media(datos)
    return sum((x - m) ** 2 for x in datos) / len(datos)


# Error estándar de la eficiencia (en puntos porcentuales) si la probabilidad de aceptar es p
def error_estandar(p, n):
    return 100 * math.sqrt(p * (1 - p) / n)


# Estadístico D de Kolmogorov-Smirnov: la mayor distancia entre la acumulada de la muestra y la teórica
def ks_estadistico(datos, cdf):
    ordenados = sorted(datos)
    n = len(ordenados)
    mayor = 0.0
    for i, x in enumerate(ordenados):
        f = cdf(x)
        mayor = max(mayor, (i + 1) / n - f, f - i / n)
    return mayor


# Eficiencia acumulada tras k candidatos, para k espaciados de forma geométrica
def curva_eficiencia(banderas, puntos=300):
    n = len(banderas)
    marcas = sorted({max(1, min(n, round(n ** (j / (puntos - 1))))) for j in range(puntos)})
    curva = []
    aceptados = 0
    siguiente = 0
    for i in range(n):
        aceptados += banderas[i]
        if siguiente < len(marcas) and i + 1 == marcas[siguiente]:
            curva.append((i + 1, aceptados / (i + 1) * 100))
            siguiente += 1
    return curva


class Resumen:

    def __init__(self, resultado):
        p = resultado.problema
        self.n = resultado.n
        self.aceptados = resultado.cantidad_aceptados()
        self.rechazados = resultado.cantidad_rechazados()
        self.eficiencia = resultado.eficiencia()
        self.eficiencia_teo = p.eficiencia_teorica()
        self.diferencia = self.eficiencia - self.eficiencia_teo        # en puntos porcentuales
        self.error_estandar = error_estandar(1 / p.cota, self.n)
        self.media_teo = p.media_teorica
        self.var_teo = p.varianza_teorica
        if self.aceptados > 0:
            self.media_exp = media(resultado.aceptados)
            self.var_exp = varianza(resultado.aceptados)
            self.ks_d = ks_estadistico(resultado.aceptados, p.cdf)
            self.ks_critico = 1.36 / math.sqrt(self.aceptados)           # valor crítico al 5 %
        else:
            self.media_exp = self.var_exp = self.ks_d = self.ks_critico = float("nan")
