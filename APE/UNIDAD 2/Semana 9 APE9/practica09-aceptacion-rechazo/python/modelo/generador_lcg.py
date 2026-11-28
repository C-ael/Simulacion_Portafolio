# Generador Congruencial Lineal (LCG): X(n+1) = (a * X(n) + c) mod m
# Con la misma semilla siempre da la misma secuencia.
class GeneradorLCG:

    def __init__(self, a, c, m, semilla):
        self.a = a
        self.c = c
        self.m = m
        self.x = semilla        # valor actual: al inicio es la semilla

    # Devuelve el siguiente número entre 0 y 1 (nunca llega a 1)
    def siguiente(self):
        self.x = (self.a * self.x + self.c) % self.m
        return self.x / self.m
