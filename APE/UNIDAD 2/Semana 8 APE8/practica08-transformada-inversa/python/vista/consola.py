# Todo lo que se imprime en la terminal
import math


def lista(valores):
    return "  ".join(f"{v:.4f}" for v in valores)


class Consola:

    def mostrar_inicio(self, n, semilla, tasa, tasas):
        print("=== Generación de variables aleatorias con la Transformada Inversa (Python) ===")
        print("Uniforme U(0,1) y exponencial con  x = -ln(1 - u) / lambda")
        print(f"N = {n}   Semilla = {semilla}   Lambda principal = {tasa}   Tasas a comparar = {tasas}")
        print()

    def mostrar_uniformes(self, uniformes, medidas, histograma, n):
        # Algoritmo 1: variables uniformes
        print("--- 1. Variables uniformes U(0,1) ---")
        print(f"Cantidad generada: {n}")
        print(f"Primeros 10 valores: {lista(uniformes[:10])}")
        print(f"Media experimental    = {medidas.media_exp:.6f}   (teórica {medidas.media_teo:.6f}, "
              f"error {medidas.error_media:.4f} %)")
        print(f"Varianza experimental = {medidas.var_exp:.6f}   (teórica {medidas.var_teo:.6f}, "
              f"error {medidas.error_var:.4f} %)")
        print(f"Histograma de U ({len(histograma.frecuencias)} intervalos de igual ancho):")
        esperada = n / len(histograma.frecuencias)
        print(f"{'Intervalo':>16}{'Observada':>12}{'Esperada':>11}")
        for i, frecuencia in enumerate(histograma.frecuencias):
            cierre = "]" if i == len(histograma.frecuencias) - 1 else ")"
            print(f"{'[' + format(histograma.limites[i], '.2f') + ', ' + format(histograma.limites[i + 1], '.2f') + cierre:>16}"
                  f"{frecuencia:>12}{esperada:>11.1f}")
        print()

    def mostrar_transformada(self, uniformes, exponenciales, tasa):
        # Algoritmo 2: transformada inversa
        print(f"--- 2. Transformada Inversa, lambda = {tasa} ---")
        print(f"Cantidad de datos generados: {len(exponenciales)}")
        print("Primeros 10 valores:")
        print(f"{'u':>10}{'x = -ln(1-u)/lambda':>24}")
        for u, x in list(zip(uniformes, exponenciales))[:10]:
            print(f"{u:>10.6f}{x:>24.6f}")
        print()

    def mostrar_medidas(self, tasa, medidas, menor_que_media):
        # Algoritmo 4: medidas experimentales contra teóricas
        print(f"--- 3 y 4. Histograma y medidas estadísticas, lambda = {tasa} ---")
        print(f"{'':<12}{'Experimental':>14}{'Teórica':>12}{'Error %':>10}")
        print(f"{'Media':<12}{medidas.media_exp:>14.6f}{medidas.media_teo:>12.6f}{medidas.error_media:>10.4f}")
        print(f"{'Varianza':<12}{medidas.var_exp:>14.6f}{medidas.var_teo:>12.6f}{medidas.error_var:>10.4f}")
        teorico = 1 - math.exp(-1)
        print(f"Valores menores que la media (1/lambda): {menor_que_media * 100:.2f} %  "
              f"(teórico {teorico * 100:.2f} %)")
        print()

    def mostrar_tabla_lambda(self, filas):
        # Algoritmo 5: tabla de la ficha con distintos lambda. filas: [(tasa, Medidas)]
        print("--- 5. Experimentación con diferentes valores de lambda ---")
        print(f"{'Lambda':>7}{'Media teórica':>15}{'Media exp.':>13}{'Error %':>9}"
              f"{'Var. teórica':>14}{'Var. exp.':>12}{'Error %':>9}")
        for tasa, m in filas:
            print(f"{tasa:>7g}{m.media_teo:>15.4f}{m.media_exp:>13.4f}{m.error_media:>9.3f}"
                  f"{m.var_teo:>14.4f}{m.var_exp:>12.4f}{m.error_var:>9.3f}")
        print()

    def mostrar_comparacion_java(self, medidas, primeros, histogramas):
        # medidas: [(dist, tasa, igual_media, igual_var)], histogramas: [(dist, tasa, igual)]
        def si_no(valor):
            return "sí" if valor else "no"
        print("=== Comparación con Java ===")
        print(f"{'Distribución':<14}{'Lambda':>8}{'Misma media':>13}{'Misma varianza':>16}")
        for distribucion, tasa, media, varianza in medidas:
            print(f"{distribucion:<14}{tasa:>8g}{si_no(media):>13}{si_no(varianza):>16}")
        if primeros is not None:
            print(f"Primeros 10 valores (u y x) iguales en Java: {si_no(primeros)}")
        for distribucion, tasa, igual in histogramas:
            print(f"Histograma {distribucion} (lambda {tasa:g}) con las mismas frecuencias en Java: {si_no(igual)}")
        print()

    def mostrar_sin_java(self):
        print("No se encontraron los archivos de Java en 'resultados/' (o no se pudieron leer).")
        print("Ejecuta primero el programa Java para poder compararlo.")
        print()

    def mostrar_mensaje(self, texto):
        print(texto)
