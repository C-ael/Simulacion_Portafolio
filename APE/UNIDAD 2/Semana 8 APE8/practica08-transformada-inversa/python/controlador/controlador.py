# Controlador: sigue los pasos de la guía y le pasa los resultados a la vista
import os

from modelo import uniforme, exponencial, comparador
from modelo.estadisticas import Medidas, proporcion_menor
from modelo.generador_lcg import GeneradorLCG
from modelo.histograma import construir_histograma
from vista.consola import Consola
from vista import archivo_csv, graficas

N = 10000                               # cantidad de números a generar (guía: 10 000)
SEMILLA = 12345
LAMBDA = 0.5                            # tasa de la Transformada Inversa (guía: 0.5)
TASAS = [0.5, 1.0, 2.0]                 # tasas que se comparan en la parte 5 (guía)
INTERVALOS_UNIFORME = 10                # intervalos del histograma de U
INTERVALOS_EXPONENCIAL = 40             # intervalos del histograma de la exponencial
INTERVALOS_COMPARACION = 60             # intervalos del histograma comparativo de lambda
A, C, M = 1664525, 1013904223, 2 ** 32  # parámetros del LCG
MAXIMO_N = 5000000                      # tope para no quedarse sin memoria

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CARPETA_RESULTADOS = os.path.join(RAIZ, "resultados")


def es_entero(valor):
    return isinstance(valor, int) and not isinstance(valor, bool)


class Controlador:

    def ejecutar(self):
        consola = Consola()
        try:
            self.correr(consola)
        except Exception as error:
            consola.mostrar_mensaje(f"Ocurrió un error inesperado: {error}")

    def revisar_parametros(self, consola):
        # Devuelve los parámetros ya revisados, o None si no se puede continuar.
        # Los valores que no sirven se avisan y se descartan, para que el programa no se caiga.
        if not es_entero(N) or not 1 <= N <= MAXIMO_N:
            consola.mostrar_mensaje(f"N debe ser un entero entre 1 y {MAXIMO_N} (ahora es {N!r}).")
            return None
        if not es_entero(SEMILLA) or SEMILLA < 0:
            consola.mostrar_mensaje(f"La semilla debe ser un entero mayor o igual que 0 (ahora es {SEMILLA!r}).")
            return None
        if not (es_entero(A) and es_entero(C) and es_entero(M)) or A < 1 or C < 0 or M < 2 or A * M + C >= 2 ** 63:
            consola.mostrar_mensaje("Los parámetros A, C, M del LCG no son válidos: deben ser enteros, "
                                    "A >= 1, C >= 0, M >= 2 y A·M + C menor que 2^63 (para que Java dé lo mismo).")
            return None
        intervalos = []
        for nombre, valor, defecto in [("INTERVALOS_UNIFORME", INTERVALOS_UNIFORME, 10),
                                       ("INTERVALOS_EXPONENCIAL", INTERVALOS_EXPONENCIAL, 40),
                                       ("INTERVALOS_COMPARACION", INTERVALOS_COMPARACION, 60)]:
            if not es_entero(valor) or not 1 <= valor <= 1000:
                consola.mostrar_mensaje(f"{nombre} debe ser un entero entre 1 y 1000: se usa {defecto}.")
                valor = defecto
            intervalos.append(valor)

        tasa = LAMBDA
        if not exponencial.es_tasa_valida(tasa):
            consola.mostrar_mensaje(f"LAMBDA debe ser un número mayor que 0 (ahora es {LAMBDA!r}): "
                                    "se omite la parte de la Transformada Inversa principal.")
            tasa = None

        tasas = []
        for t in (TASAS if isinstance(TASAS, (list, tuple)) else []):
            if not exponencial.es_tasa_valida(t):
                consola.mostrar_mensaje(f"Se ignora la tasa {t!r}: lambda debe ser un número mayor que 0.")
            elif t not in tasas:
                tasas.append(t)
        if not tasas:
            consola.mostrar_mensaje("No hay tasas válidas en TASAS: se omite la comparación de lambda.")
        return tasa, tasas, intervalos

    def correr(self, consola):
        revisados = self.revisar_parametros(consola)
        if revisados is None:
            return
        tasa, tasas, (intervalos_u, intervalos_x, intervalos_comparacion) = revisados
        consola.mostrar_inicio(N, SEMILLA, tasa, tasas)

        # Algoritmo 1: variables uniformes
        uniformes = uniforme.generar_uniformes(GeneradorLCG(A, C, M, SEMILLA), N)
        medidas_u = Medidas(uniformes, uniforme.media_teorica(), uniforme.varianza_teorica())
        histograma_u = construir_histograma(uniformes, intervalos_u, 0.0, 1.0)
        consola.mostrar_uniformes(uniformes, medidas_u, histograma_u, N)
        medidas = {("uniforme", 0.0): medidas_u}
        histogramas = {("uniforme", 0.0): histograma_u}

        # Algoritmos 2, 3 y 4: Transformada Inversa, histograma y medidas con el lambda principal
        exponenciales = None
        histograma_x = None
        if tasa is not None:
            exponenciales = exponencial.generar_exponenciales(uniformes, tasa)
            consola.mostrar_transformada(uniformes, exponenciales, tasa)
            medidas_x = Medidas(exponenciales, exponencial.media_teorica(tasa), exponencial.varianza_teorica(tasa))
            histograma_x = construir_histograma(exponenciales, intervalos_x, 0.0, max(exponenciales))
            consola.mostrar_medidas(tasa, medidas_x, proporcion_menor(exponenciales, 1 / tasa))
            medidas[("exponencial", float(tasa))] = medidas_x
            histogramas[("exponencial", float(tasa))] = histograma_x

        # Algoritmo 5: la misma muestra uniforme con distintos lambda
        muestras = []
        if tasas:
            for t in tasas:
                x = exponencial.generar_exponenciales(uniformes, t)
                m = Medidas(x, exponencial.media_teorica(t), exponencial.varianza_teorica(t))
                muestras.append((t, x, m))
                medidas[("exponencial", float(t))] = m
            consola.mostrar_tabla_lambda([(t, m) for t, _, m in muestras])

            self.hacer_graficas(consola, uniformes, medidas_u, histograma_u, tasa, histograma_x,
                            medidas.get(("exponencial", float(tasa))) if tasa is not None else None,
                            muestras, intervalos_comparacion)

    def guardar_y_comparar(self, consola, uniformes, exponenciales, medidas, histogramas):
        try:
            archivo_csv.guardar_medidas(os.path.join(CARPETA_RESULTADOS, "medidas_python.csv"), medidas, N)
            archivo_csv.guardar_histogramas(os.path.join(CARPETA_RESULTADOS, "histogramas_python.csv"), histogramas)
            if exponenciales is not None:
                archivo_csv.guardar_primeros(os.path.join(CARPETA_RESULTADOS, "primeros_python.csv"),
                                             uniformes, exponenciales)
        except OSError as error:
            consola.mostrar_mensaje(f"No se pudieron guardar los CSV: {error}")

        java_medidas = comparador.leer_medidas(os.path.join(CARPETA_RESULTADOS, "medidas_java.csv"))
        java_histogramas = comparador.leer_histogramas(os.path.join(CARPETA_RESULTADOS, "histogramas_java.csv"))
        java_primeros = comparador.leer_primeros(os.path.join(CARPETA_RESULTADOS, "primeros_java.csv"))
        if java_medidas is None or java_histogramas is None:
            consola.mostrar_sin_java()
            return
        primeros = None
        if exponenciales is not None and java_primeros is not None:
            primeros = comparador.primeros_iguales(uniformes, exponenciales, java_primeros)
        consola.mostrar_comparacion_java(comparador.comparar_medidas(medidas, java_medidas), primeros,
                                         comparador.comparar_histogramas(histogramas, java_histogramas))

    def hacer_graficas(self, consola, uniformes, medidas_u, histograma_u, tasa, histograma_x, medidas_x,
                       muestras, intervalos_comparacion):
        # Si algo falla al graficar, el resto del programa ya terminó bien
        try:
            graficas.grafica_uniformes(histograma_u, medidas_u, N)
            if tasa is not None:
                graficas.grafica_transformada_inversa(uniformes, tasa)
                graficas.grafica_exponencial(histograma_x, tasa, medidas_x, N)
            if muestras:
                limite = 6 / min(t for t, _, _ in muestras)         # 6 / lambda mínimo cubre casi toda la cola
                datos = [(t, construir_histograma(x, intervalos_comparacion, 0.0, limite)) for t, x, _ in muestras]
                graficas.grafica_comparacion(datos, N)
            consola.mostrar_mensaje("Gráficas guardadas en la carpeta graficas/.")
            graficas.mostrar()
        except Exception as error:
            consola.mostrar_mensaje(f"No se pudieron dibujar las gráficas: {error}")
