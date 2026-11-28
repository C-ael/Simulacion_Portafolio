# Lee los archivos que dejó Java y los compara con los resultados de Python
import csv
import math

TOLERANCIA = 1e-8       # diferencia máxima aceptada (los decimales se guardan con 12 cifras)


def leer(ruta):
    # Devuelve las filas del CSV, o None si el archivo no existe o está dañado
    try:
        with open(ruta, encoding="utf-8", newline="") as archivo:
            filas = list(csv.DictReader(archivo))
        return filas if filas else None
    except (OSError, csv.Error, UnicodeDecodeError):
        return None


def leer_ejecuciones(ruta):
    # {(problema, n): (aceptados, rechazados, media, varianza)}
    filas = leer(ruta)
    if filas is None:
        return None
    try:
        return {(f["problema"], int(f["n"])): (int(f["aceptados"]), int(f["rechazados"]),
                                               float(f["media"]), float(f["varianza"]))
                for f in filas}
    except (KeyError, ValueError):
        return None


def leer_histogramas(ruta):
    # {(problema, n): [frecuencias]}
    filas = leer(ruta)
    if filas is None:
        return None
    try:
        histogramas = {}
        for f in filas:
            histogramas.setdefault((f["problema"], int(f["n"])), []).append(int(f["frecuencia"]))
        return histogramas
    except (KeyError, ValueError):
        return None


def casi_iguales(a, b):
    if math.isnan(a) and math.isnan(b):
        return True
    return abs(a - b) < TOLERANCIA


def comparar(resumenes, histogramas, java_ejecuciones, java_histogramas):
    # resumenes: {(problema, n): Resumen}, histogramas: {(problema, n): Histograma}
    # Devuelve una fila por simulación: (problema, n, ¿mismos conteos?, ¿misma media y varianza?, ¿mismo histograma?)
    filas = []
    for clave, r in resumenes.items():
        otra = java_ejecuciones.get(clave)
        if otra is None:
            filas.append((clave[0], clave[1], False, False, False))
            continue
        conteos = otra[0] == r.aceptados and otra[1] == r.rechazados
        medidas = casi_iguales(r.media_exp, otra[2]) and casi_iguales(r.var_exp, otra[3])
        hist = java_histogramas.get(clave) == histogramas[clave].frecuencias
        filas.append((clave[0], clave[1], conteos, medidas, hist))
    return filas
