# Problema: una distribución objetivo f(x), una propuesta g(x) y la constante M tal que f(x) <= M·g(x).
# Cada problema sabe generar un candidato con su propuesta y calcular la probabilidad de aceptarlo.
import math


class Problema:

    def __init__(self, clave, titulo, objetivo, propuesta, cota, f, g, generar, cdf, media, varianza):
        self.clave = clave              # nombre corto para archivos y tablas ("f1", "f2", "f3")
        self.titulo = titulo
        self.objetivo = objetivo        # texto de f(x), para mostrar
        self.propuesta = propuesta      # texto de g(x), para mostrar
        self.cota = cota                # M
        self.f = f                      # densidad objetivo
        self.g = g                      # densidad propuesta
        self.generar = generar          # función que recibe el generador y devuelve un candidato X ~ g
        self.cdf = cdf                  # distribución acumulada de f (para la prueba de Kolmogorov-Smirnov)
        self.media_teorica = media
        self.varianza_teorica = varianza

    # E = 1/M: de cada M candidatos se acepta en promedio uno
    def eficiencia_teorica(self):
        return 100.0 / self.cota

    # R = f(X) / (M·g(X)): la probabilidad de aceptar al candidato X
    def probabilidad_aceptacion(self, x):
        denominador = self.cota * self.g(x)
        if denominador == 0:
            return 0.0                  # donde g vale 0 no se puede aceptar
        return self.f(x) / denominador

    # Comprueba que f(x) <= M·g(x) en 1000 puntos de (0, 1]; si no se cumple, M no sirve
    def cota_valida(self, puntos=1000):
        for i in range(1, puntos + 1):
            x = i / puntos
            if self.f(x) > self.cota * self.g(x) + 1e-12:
                return False
        return True


def crear_problemas():
    # Problema 1 (guía, parte principal): f(x) = 2x con propuesta uniforme, M = 2
    p1 = Problema("f1", "f(x) = 2x con propuesta uniforme", "f(x) = 2x", "g(x) = 1", 2.0,
                  lambda x: 2 * x, lambda x: 1.0,
                  lambda gen: gen.siguiente(),
                  lambda x: x * x, 2 / 3, 1 / 18)
    # Problema 2 (guía, actividad complementaria): f(x) = 3x² con propuesta uniforme, M = 3
    p2 = Problema("f2", "f(x) = 3x² con propuesta uniforme", "f(x) = 3x²", "g(x) = 1", 3.0,
                  lambda x: 3 * x * x, lambda x: 1.0,
                  lambda gen: gen.siguiente(),
                  lambda x: x ** 3, 3 / 4, 3 / 80)
    # Problema 3 (experimento extra): la misma f(x) = 3x², pero con propuesta g(x) = 2x, M = 3/2.
    # Un candidato con densidad 2x se genera con la Transformada Inversa: X = raíz(U)
    p3 = Problema("f3", "f(x) = 3x² con propuesta g(x) = 2x", "f(x) = 3x²", "g(x) = 2x", 1.5,
                  lambda x: 3 * x * x, lambda x: 2 * x,
                  lambda gen: math.sqrt(gen.siguiente()),
                  lambda x: x ** 3, 3 / 4, 3 / 80)
    return [p1, p2, p3]
