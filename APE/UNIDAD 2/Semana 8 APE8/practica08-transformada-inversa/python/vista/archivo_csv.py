# Guarda los resultados en CSV (mismo formato que Java)
import os


def abrir(ruta):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    return open(ruta, "w", encoding="utf-8")


def guardar_medidas(ruta, medidas, n):
    # medidas: {(distribucion, lambda): Medidas}   (para la uniforme lambda = 0)
    with abrir(ruta) as archivo:
        archivo.write("distribucion,lambda,n,media,varianza\n")
        for (distribucion, tasa), m in medidas.items():
            archivo.write(f"{distribucion},{tasa},{n},{m.media_exp:.12f},{m.var_exp:.12f}\n")


def guardar_primeros(ruta, uniformes, exponenciales, cantidad=10):
    with abrir(ruta) as archivo:
        archivo.write("i,u,x\n")
        for i in range(min(cantidad, len(uniformes))):
            archivo.write(f"{i + 1},{uniformes[i]:.12f},{exponenciales[i]:.12f}\n")


def guardar_histogramas(ruta, histogramas):
    # histogramas: {(distribucion, lambda): Histograma}
    with abrir(ruta) as archivo:
        archivo.write("distribucion,lambda,intervalo,limite_inferior,limite_superior,frecuencia\n")
        for (distribucion, tasa), h in histogramas.items():
            for i, frecuencia in enumerate(h.frecuencias):
                archivo.write(f"{distribucion},{tasa},{i + 1},{h.limites[i]:.12f},"
                              f"{h.limites[i + 1]:.12f},{frecuencia}\n")
