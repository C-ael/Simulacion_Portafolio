# Lee los archivos que dejó Java y los compara con los resultados de Python
import csv

TOLERANCIA = 1e-8       # diferencia máxima aceptada (los decimales se guardan con 12 cifras)


def leer(ruta):
    # Devuelve las filas del CSV, o None si el archivo no existe o está dañado
    try:
        with open(ruta, encoding="utf-8", newline="") as archivo:
            filas = list(csv.DictReader(archivo))
        return filas if filas else None
    except (OSError, csv.Error, UnicodeDecodeError):
        return None


def leer_medidas(ruta):
    filas = leer(ruta)
    if filas is None:
        return None
    try:
        return {(f["distribucion"], round(float(f["lambda"]), 9)): (float(f["media"]), float(f["varianza"]))
                for f in filas}
    except (KeyError, ValueError):
        return None


def leer_primeros(ruta):
    filas = leer(ruta)
    if filas is None:
        return None
    try:
        return [(float(f["u"]), float(f["x"])) for f in filas]
    except (KeyError, ValueError):
        return None


def leer_histogramas(ruta):
    filas = leer(ruta)
    if filas is None:
        return None
    try:
        histogramas = {}
        for f in filas:
            clave = (f["distribucion"], round(float(f["lambda"]), 9))
            histogramas.setdefault(clave, []).append(int(f["frecuencia"]))
        return histogramas
    except (KeyError, ValueError):
        return None


def comparar_medidas(python, java):
    # python: {(distribucion, lambda): Medidas}.  Devuelve una fila por distribución:
    # (distribucion, lambda, ¿misma media?, ¿misma varianza?)
    filas = []
    for (distribucion, tasa), m in python.items():
        otra = java.get((distribucion, round(tasa, 9)))
        if otra is None:
            filas.append((distribucion, tasa, False, False))
        else:
            filas.append((distribucion, tasa, abs(m.media_exp - otra[0]) < TOLERANCIA,
                          abs(m.var_exp - otra[1]) < TOLERANCIA))
    return filas


def primeros_iguales(uniformes, exponenciales, java):
    if len(java) != min(10, len(uniformes)):
        return False
    return all(abs(uniformes[i] - u) < TOLERANCIA and abs(exponenciales[i] - x) < TOLERANCIA
               for i, (u, x) in enumerate(java))


def comparar_histogramas(python, java):
    # python: {(distribucion, lambda): Histograma}.  Devuelve (distribucion, lambda, ¿mismas frecuencias?)
    return [(d, tasa, java.get((d, round(tasa, 9))) == h.frecuencias) for (d, tasa), h in python.items()]
