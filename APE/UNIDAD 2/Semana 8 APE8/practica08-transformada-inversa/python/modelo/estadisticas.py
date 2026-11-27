# Medidas estadísticas de una muestra y su comparación con las teóricas


def media(datos):
    return sum(datos) / len(datos)


def varianza(datos):
    # Varianza poblacional: promedio de los cuadrados de las diferencias con la media
    m = media(datos)
    return sum((x - m) ** 2 for x in datos) / len(datos)


def error_porcentual(experimental, teorico):
    return abs(experimental - teorico) / teorico * 100


def proporcion_menor(datos, limite):
    # Qué parte de los datos es menor que "limite" (entre 0 y 1)
    return sum(1 for x in datos if x < limite) / len(datos)


class Medidas:
    # Media y varianza experimentales y teóricas, con su error porcentual
    def __init__(self, datos, media_teorica, varianza_teorica):
        self.media_exp = media(datos)
        self.var_exp = varianza(datos)
        self.media_teo = media_teorica
        self.var_teo = varianza_teorica
        self.error_media = error_porcentual(self.media_exp, media_teorica)
        self.error_var = error_porcentual(self.var_exp, varianza_teorica)
