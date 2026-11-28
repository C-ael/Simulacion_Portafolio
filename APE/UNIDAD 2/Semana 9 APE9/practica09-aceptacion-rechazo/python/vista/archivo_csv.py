# Guarda los resultados en CSV (mismo formato que Java)
import os


def abrir(ruta):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    return open(ruta, "w", encoding="utf-8")


def guardar_ejecuciones(ruta, resumenes):
    # resumenes: {(problema, n): Resumen}
    with abrir(ruta) as archivo:
        archivo.write("problema,n,aceptados,rechazados,media,varianza\n")
        for (problema, n), r in resumenes.items():
            archivo.write(f"{problema},{n},{r.aceptados},{r.rechazados},{r.media_exp:.12f},{r.var_exp:.12f}\n")


def guardar_histogramas(ruta, histogramas):
    # histogramas: {(problema, n): Histograma}
    with abrir(ruta) as archivo:
        archivo.write("problema,n,intervalo,limite_inferior,limite_superior,frecuencia\n")
        for (problema, n), h in histogramas.items():
            for i, frecuencia in enumerate(h.frecuencias):
                archivo.write(f"{problema},{n},{i + 1},{h.limites[i]:.12f},{h.limites[i + 1]:.12f},{frecuencia}\n")
