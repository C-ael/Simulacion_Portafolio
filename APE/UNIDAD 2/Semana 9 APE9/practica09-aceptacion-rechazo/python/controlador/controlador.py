# Controlador: sigue los pasos de la guía y le pasa los resultados a la vista
import os

from modelo import comparador
from modelo.aceptacion_rechazo import simular
from modelo.estadisticas import Resumen, curva_eficiencia
from modelo.generador_lcg import GeneradorLCG
from modelo.histograma import construir_histograma
from modelo.problema import crear_problemas
from vista.consola import Consola
from vista import archivo_csv, graficas

TAMANOS = [1000, 5000, 10000]           # candidatos de cada simulación (guía: 1 000, 5 000 y 10 000)
SEMILLA = 12345
INTERVALOS = 20                         # intervalos de los histogramas
A, C, M = 1664525, 1013904223, 2 ** 32  # parámetros del LCG
MAXIMO_N = 2000000                      # tope para no quedarse sin memoria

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
        # Devuelve (tamaños, intervalos) ya revisados, o None si no se puede continuar.
        # Los valores que no sirven se avisan y se descartan, para que el programa no se caiga.
        if not es_entero(SEMILLA) or SEMILLA < 0:
            consola.mostrar_mensaje(f"La semilla debe ser un entero mayor o igual que 0 (ahora es {SEMILLA!r}).")
            return None
        if not (es_entero(A) and es_entero(C) and es_entero(M)) or A < 1 or C < 0 or M < 2 or A * M + C >= 2 ** 63:
            consola.mostrar_mensaje("Los parámetros A, C, M del LCG no son válidos: deben ser enteros, "
                                    "A >= 1, C >= 0, M >= 2 y A·M + C menor que 2^63 (para que Java dé lo mismo).")
            return None
        tamanos = []
        for n in (TAMANOS if isinstance(TAMANOS, (list, tuple)) else []):
            if not es_entero(n) or not 1 <= n <= MAXIMO_N:
                consola.mostrar_mensaje(f"Se ignora el tamaño {n!r}: debe ser un entero entre 1 y {MAXIMO_N}.")
            elif n not in tamanos:
                tamanos.append(n)
        if not tamanos:
            consola.mostrar_mensaje("No hay tamaños válidos en TAMANOS: no hay nada que simular.")
            return None
        intervalos = INTERVALOS
        if not es_entero(intervalos) or not 1 <= intervalos <= 1000:
            consola.mostrar_mensaje(f"INTERVALOS debe ser un entero entre 1 y 1000: se usa 20.")
            intervalos = 20
        return sorted(tamanos), intervalos

    def correr(self, consola):
        revisados = self.revisar_parametros(consola)
        if revisados is None:
            return
        tamanos, intervalos = revisados

        problemas = []
        for problema in crear_problemas():
            if problema.cota_valida():
                problemas.append(problema)
            else:
                consola.mostrar_mensaje(f"Se omite {problema.clave}: M = {problema.cota} no cumple f(x) <= M·g(x).")
        if not problemas:
            return
        consola.mostrar_inicio(tamanos, SEMILLA, problemas, intervalos)

        resumenes = {}                  # (problema, n) -> Resumen
        histogramas = {}                # (problema, n) -> Histograma de los aceptados
        puntos = []                     # (problema, Resultado con todos los candidatos): la simulación más pequeña
        curvas = []                     # (problema, eficiencia acumulada): la simulación más grande
        for problema in problemas:
            consola.mostrar_problema(problema)
            lista = []
            for n in tamanos:
                # Cada simulación empieza con la misma semilla, así la de 1 000 es el inicio de la de 10 000
                resultado = simular(problema, n, GeneradorLCG(A, C, M, SEMILLA), conservar_puntos=(n == tamanos[0]))
                resumen = Resumen(resultado)
                resumenes[(problema.clave, n)] = resumen
                histogramas[(problema.clave, n)] = construir_histograma(resultado.aceptados, intervalos, 0.0, 1.0)
                lista.append(resumen)
                if n == tamanos[0]:
                    puntos.append((problema, resultado))
                if n == tamanos[-1]:
                    curvas.append((problema, curva_eficiencia(resultado.banderas)))
            if problema.clave == problemas[0].clave:
                consola.mostrar_primeros(problema, puntos[-1][1])
            consola.mostrar_tabla(lista)

        self.guardar_y_comparar(consola, resumenes, histogramas)
        self.hacer_graficas(consola, problemas, tamanos, resumenes, histogramas, puntos, curvas)

    def guardar_y_comparar(self, consola, resumenes, histogramas):
        try:
            archivo_csv.guardar_ejecuciones(os.path.join(CARPETA_RESULTADOS, "ejecuciones_python.csv"), resumenes)
            archivo_csv.guardar_histogramas(os.path.join(CARPETA_RESULTADOS, "histogramas_python.csv"), histogramas)
        except OSError as error:
            consola.mostrar_mensaje(f"No se pudieron guardar los CSV: {error}")

        java_ejecuciones = comparador.leer_ejecuciones(os.path.join(CARPETA_RESULTADOS, "ejecuciones_java.csv"))
        java_histogramas = comparador.leer_histogramas(os.path.join(CARPETA_RESULTADOS, "histogramas_java.csv"))
        if java_ejecuciones is None or java_histogramas is None:
            consola.mostrar_sin_java()
            return
        consola.mostrar_comparacion_java(comparador.comparar(resumenes, histogramas, java_ejecuciones,
                                                             java_histogramas))

    def hacer_graficas(self, consola, problemas, tamanos, resumenes, histogramas, puntos, curvas):
        # Si algo falla al graficar, el resto del programa ya terminó bien
        try:
            graficas.grafica_aceptacion_rechazo(puntos)
            filas = [(p, {n: (histogramas[(p.clave, n)], resumenes[(p.clave, n)]) for n in tamanos})
                     for p in problemas]
            graficas.grafica_histogramas(filas, tamanos)
            graficas.grafica_eficiencia(curvas)
            por_clave = {p.clave: p for p in problemas}
            if "f2" in por_clave and "f3" in por_clave:
                n = tamanos[-1]
                graficas.grafica_propuestas(por_clave["f2"], por_clave["f3"],
                                            resumenes[("f2", n)], resumenes[("f3", n)])
            consola.mostrar_mensaje("Gráficas guardadas en la carpeta graficas/.")
            graficas.mostrar()
        except Exception as error:
            consola.mostrar_mensaje(f"No se pudieron dibujar las gráficas: {error}")
