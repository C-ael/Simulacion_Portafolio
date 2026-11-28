# Todo lo que se imprime en la terminal
import math


def decimal(valor, cifras=4):
    return "n/a" if math.isnan(valor) else f"{valor:.{cifras}f}"


class Consola:

    def mostrar_inicio(self, tamanos, semilla, problemas, intervalos):
        print("=== Método de aceptación-rechazo de Von Neumann (Python) ===")
        print("Se genera un candidato X con la propuesta g(x) y un U uniforme; se acepta X si U <= f(X) / (M·g(X)).")
        print(f"Candidatos por simulación = {tamanos}   Semilla = {semilla}   Intervalos del histograma = {intervalos}")
        print(f"Problemas: {', '.join(p.clave for p in problemas)}")
        print()

    def mostrar_problema(self, problema):
        print(f"--- {problema.titulo} ---")
        print(f"Objetivo: {problema.objetivo}    Propuesta: {problema.propuesta}    "
              f"M = {problema.cota:g}    Eficiencia teórica = 1/M = {problema.eficiencia_teorica():.2f} %")

    def mostrar_primeros(self, problema, resultado, cantidad=10):
        # Los primeros candidatos, paso a paso, para ver cómo se decide cada uno
        print(f"Primeros {cantidad} candidatos de la simulación con N = {resultado.n}:")
        print(f"{'#':>3}{'X':>10}{'U':>10}{'f(X)':>10}{'M·g(X)':>10}{'R':>10}   Decisión")
        for i in range(min(cantidad, resultado.n)):
            x = resultado.candidatos[i]
            u = resultado.uniformes[i]
            r = problema.probabilidad_aceptacion(x)
            decision = "aceptado" if resultado.banderas[i] else "rechazado"
            print(f"{i + 1:>3}{x:>10.4f}{u:>10.4f}{problema.f(x):>10.4f}{problema.cota * problema.g(x):>10.4f}"
                  f"{r:>10.4f}   {decision}")

    def mostrar_tabla(self, resumenes):
        # Tabla de la guía: candidatos, aceptados, rechazados y eficiencia; y su comparación con la teórica
        print("Aceptados, rechazados y eficiencia:")
        print(f"{'Candidatos':>11}{'Aceptados':>11}{'Rechazados':>12}{'Eficiencia %':>14}{'Teórica %':>11}"
              f"{'Diferencia':>12}{'Error est.':>12}")
        for r in resumenes:
            print(f"{r.n:>11}{r.aceptados:>11}{r.rechazados:>12}{r.eficiencia:>14.2f}{r.eficiencia_teo:>11.2f}"
                  f"{r.diferencia:>+12.2f}{r.error_estandar:>12.2f}")
        print("(Diferencia y error estándar en puntos porcentuales.)")
        print("Calidad de los valores aceptados:")
        print(f"{'Candidatos':>11}{'Media exp.':>12}{'Media teo.':>12}{'Var. exp.':>12}{'Var. teo.':>12}"
              f"{'KS D':>9}{'Crítico':>9}  ¿Ajusta?")
        for r in resumenes:
            ajusta = "n/a" if math.isnan(r.ks_d) else ("sí" if r.ks_d < r.ks_critico else "no")
            print(f"{r.n:>11}{decimal(r.media_exp):>12}{r.media_teo:>12.4f}{decimal(r.var_exp, 5):>12}"
                  f"{r.var_teo:>12.5f}{decimal(r.ks_d):>9}{decimal(r.ks_critico):>9}  {ajusta}")
        print()

    def mostrar_comparacion_java(self, filas):
        def si_no(valor):
            return "sí" if valor else "no"
        print("=== Comparación con Java ===")
        print(f"{'Problema':<10}{'Candidatos':>11}{'Mismos conteos':>16}{'Media y varianza':>18}{'Histograma':>12}")
        for problema, n, conteos, medidas, histograma in filas:
            print(f"{problema:<10}{n:>11}{si_no(conteos):>16}{si_no(medidas):>18}{si_no(histograma):>12}")
        print()

    def mostrar_sin_java(self):
        print("No se encontraron los archivos de Java en 'resultados/' (o no se pudieron leer).")
        print("Ejecuta primero el programa Java para poder compararlo.")
        print()

    def mostrar_mensaje(self, texto):
        print(texto)
