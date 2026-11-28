# Gráficas de la práctica. Se guardan en la carpeta graficas/ y se muestran en pantalla.
import math
import os

import matplotlib
if os.name == "posix" and not os.environ.get("DISPLAY") and not os.environ.get("WAYLAND_DISPLAY"):
    matplotlib.use("Agg")       # sin pantalla: solo se guardan los archivos
import matplotlib.pyplot as plt

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CARPETA = os.path.join(RAIZ, "graficas")
COLORES = {"f1": "tab:blue", "f2": "tab:orange", "f3": "tab:green"}
ACEPTADO = "tab:green"
RECHAZADO = "tab:red"


def guardar(figura, nombre):
    figura.tight_layout()
    os.makedirs(CARPETA, exist_ok=True)
    figura.savefig(os.path.join(CARPETA, nombre), dpi=150)


def curva(funcion, puntos=300):
    xs = [i / puntos for i in range(puntos + 1)]
    return xs, [funcion(x) for x in xs]


def grafica_aceptacion_rechazo(datos):
    # datos: [(Problema, Resultado con puntos)]. Cada candidato es un punto (X, U·M·g(X)):
    # queda aceptado si cae debajo de la curva f(x) y rechazado si cae entre f(x) y M·g(x).
    figura, ejes = plt.subplots(1, len(datos), figsize=(5.6 * len(datos), 5.2), squeeze=False)
    for eje, (problema, resultado) in zip(ejes[0], datos):
        alturas = [u * problema.cota * problema.g(x) for x, u in zip(resultado.candidatos, resultado.uniformes)]
        for aceptado, color, etiqueta in [(1, ACEPTADO, "aceptados"), (0, RECHAZADO, "rechazados")]:
            xs = [x for x, b in zip(resultado.candidatos, resultado.banderas) if b == aceptado]
            ys = [y for y, b in zip(alturas, resultado.banderas) if b == aceptado]
            eje.scatter(xs, ys, s=9, color=color, alpha=0.65, label=f"{etiqueta} ({len(xs)})")
        xs, fs = curva(problema.f)
        eje.plot(xs, fs, color="black", linewidth=2, label=f"{problema.objetivo}")
        xs, envolvente = curva(lambda x: problema.cota * problema.g(x))
        eje.plot(xs, envolvente, color="tab:blue", linestyle="--", linewidth=1.5,
                 label=f"M·g(x), M = {problema.cota:g}")
        eje.set_xlim(0, 1)
        eje.set_ylim(0, max(envolvente) * 1.05)
        eje.set_xlabel("x (candidato)")
        eje.set_ylabel("u · M · g(x)")
        eje.set_title(f"{problema.titulo}\nN = {resultado.n}: eficiencia {resultado.eficiencia():.1f} % "
                      f"(teórica {problema.eficiencia_teorica():.1f} %)", fontsize=10)
        eje.grid(True, alpha=0.4)
        eje.legend(loc="upper left", fontsize=8)
    guardar(figura, "aceptacion_rechazo.png")


def grafica_histogramas(filas, tamanos):
    # filas: [(Problema, {n: (Histograma, Resumen)})]. Un renglón por problema y una columna por tamaño.
    figura, ejes = plt.subplots(len(filas), len(tamanos), figsize=(4.8 * len(tamanos), 3.7 * len(filas)),
                                squeeze=False)
    for fila, (problema, por_n) in enumerate(filas):
        techo = max(problema.f(1.0), 1.0)
        for columna, n in enumerate(tamanos):
            eje = ejes[fila][columna]
            histograma, resumen = por_n[n]
            densidades = histograma.densidades()
            eje.bar(histograma.limites[:-1], densidades, width=histograma.ancho, align="edge",
                    color=COLORES.get(problema.clave, "tab:blue"), alpha=0.75, edgecolor="white",
                    label="Histograma de los aceptados")
            xs, fs = curva(problema.f)
            eje.plot(xs, fs, color="red", linewidth=2, label=f"Densidad teórica {problema.objetivo}")
            eje.set_xlim(0, 1)
            eje.set_ylim(0, max(techo, max(densidades)) * 1.15)
            eje.set_title(f"{problema.clave}: N = {n}, {resumen.aceptados} aceptados", fontsize=10)
            eje.set_xlabel("x")
            if columna == 0:
                eje.set_ylabel("Densidad")
                eje.legend(loc="upper left", fontsize=7)
            eje.grid(True, alpha=0.4)
    guardar(figura, "histogramas_por_n.png")


def grafica_eficiencia(curvas):
    # curvas: [(Problema, [(k, eficiencia acumulada)])]. Se ve cómo la eficiencia se estabiliza en 1/M.
    figura, eje = plt.subplots(figsize=(10, 5.2))
    for problema, puntos in curvas:
        color = COLORES.get(problema.clave, "tab:blue")
        ks = [k for k, _ in puntos]
        p = 1 / problema.cota
        teorica = problema.eficiencia_teorica()
        eje.plot(ks, [e for _, e in puntos], color=color, linewidth=1.6,
                 label=f"{problema.clave} ({problema.objetivo}, {problema.propuesta}): experimental")
        eje.axhline(teorica, color=color, linestyle="--", linewidth=1.2)
        banda = [100 * 2 * math.sqrt(p * (1 - p) / k) for k in ks]
        eje.fill_between(ks, [max(0, teorica - b) for b in banda], [min(100, teorica + b) for b in banda],
                         color=color, alpha=0.12)
    eje.set_xscale("log")
    eje.set_ylim(0, 105)
    eje.set_xlabel("Candidatos generados (escala logarítmica)")
    eje.set_ylabel("Eficiencia acumulada (%)")
    eje.set_title("La eficiencia experimental se acerca a 1/M al generar más candidatos\n"
                  "línea punteada = eficiencia teórica, franja = ±2 errores estándar")
    eje.grid(True, which="both", alpha=0.4)
    eje.legend(fontsize=8, loc="best")
    guardar(figura, "eficiencia_vs_n.png")


def grafica_propuestas(uniforme, triangular, resumen_uniforme, resumen_triangular):
    # La misma f(x) = 3x² con dos propuestas: izquierda, qué tan cerca queda cada envolvente; derecha, la eficiencia.
    figura, (eje_izq, eje_der) = plt.subplots(1, 2, figsize=(12, 5.2))
    xs, fs = curva(uniforme.f)
    eje_izq.plot(xs, fs, color="black", linewidth=2.2, label=f"Objetivo {uniforme.objetivo}")
    for problema, color in [(uniforme, "tab:orange"), (triangular, "tab:green")]:
        xs, envolvente = curva(lambda x, p=problema: p.cota * p.g(x))
        eje_izq.plot(xs, envolvente, color=color, linestyle="--", linewidth=2,
                     label=f"M·g(x) con {problema.propuesta} (M = {problema.cota:g})")
        eje_izq.fill_between(xs, fs, envolvente, color=color, alpha=0.15)
    eje_izq.set_xlim(0, 1)
    eje_izq.set_ylim(0, 3.2)
    eje_izq.set_xlabel("x")
    eje_izq.set_ylabel("Altura")
    eje_izq.set_title("Zona de rechazo: entre la envolvente y f(x)")
    eje_izq.grid(True, alpha=0.4)
    eje_izq.legend(fontsize=8, loc="upper left")

    etiquetas = [f"g(x) = 1\nM = {uniforme.cota:g}", f"g(x) = 2x\nM = {triangular.cota:g}"]
    teoricas = [uniforme.eficiencia_teorica(), triangular.eficiencia_teorica()]
    experimentales = [resumen_uniforme.eficiencia, resumen_triangular.eficiencia]
    posiciones = [0, 1]
    ancho = 0.35
    barras_t = eje_der.bar([p - ancho / 2 for p in posiciones], teoricas, ancho, color="tab:gray", label="Teórica (1/M)")
    barras_e = eje_der.bar([p + ancho / 2 for p in posiciones], experimentales, ancho, color="tab:blue",
                           label=f"Experimental (N = {resumen_uniforme.n})")
    for barra in list(barras_t) + list(barras_e):
        eje_der.text(barra.get_x() + barra.get_width() / 2, barra.get_height() + 1, f"{barra.get_height():.1f} %",
                     ha="center", fontsize=9)
    eje_der.set_xticks(posiciones)
    eje_der.set_xticklabels(etiquetas)
    eje_der.set_ylim(0, 85)
    eje_der.set_ylabel("Eficiencia (%)")
    eje_der.set_title("Una propuesta más parecida a f(x) rechaza menos")
    eje_der.grid(True, axis="y", alpha=0.4)
    eje_der.legend(fontsize=8)
    guardar(figura, "comparacion_propuesta.png")


def mostrar():
    if matplotlib.get_backend().lower() != "agg":
        plt.show()
