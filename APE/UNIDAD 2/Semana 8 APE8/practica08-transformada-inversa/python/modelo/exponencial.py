# Distribución exponencial con la Transformada Inversa
# F(x) = 1 - e^(-lambda x)   →   x = F^-1(u) = -ln(1 - u) / lambda
import math


def es_tasa_valida(tasa):
    # lambda tiene que ser un número real mayor que cero
    return (isinstance(tasa, (int, float)) and not isinstance(tasa, bool)
            and math.isfinite(tasa) and tasa > 0)


def transformada_inversa(u, tasa):
    return -math.log(1 - u) / tasa


def generar_exponenciales(uniformes, tasa):
    # Algoritmo 2: transforma cada u en un valor exponencial
    return [transformada_inversa(u, tasa) for u in uniformes]


def densidad(x, tasa):
    # f(x) = lambda · e^(-lambda x), para x >= 0
    return tasa * math.exp(-tasa * x) if x >= 0 else 0.0


def media_teorica(tasa):
    return 1 / tasa


def varianza_teorica(tasa):
    return 1 / tasa ** 2
