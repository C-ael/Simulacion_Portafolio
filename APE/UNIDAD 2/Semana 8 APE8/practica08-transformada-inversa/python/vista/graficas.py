# Gráficas de la práctica. Se guardan en la carpeta graficas/ y se muestran en pantalla.
import os

import math

import matplotlib
if os.name == "posix" and not os.environ.get("DISPLAY") and not os.environ.get("WAYLAND_DISPLAY"):
    matplotlib.use("Agg")       # sin pantalla: solo se guardan los archivos
import matplotlib.pyplot as plt

from modelo import exponencial

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CARPETA = os.path.join(RAIZ, "graficas")
COLORES = ["tab:blue", "tab:orange", "tab:green", "tab:red", "tab:purple", "tab:brown"]


def guardar(figura, nombre):
    figura.tight_layout()
    os.makedirs(CARPETA, exist_ok=True)
    figura.savefig(os.path.join(CARPETA, nombre), dpi=150)


def barras(eje, histograma, color, etiqueta, transparencia=0.8):
    eje.bar(histograma.limites[:-1], histograma.densidades(), width=histograma.ancho, align="edge",
            color=color, alpha=transparencia, edgecolor="white", label=etiqueta)


def grafica_uniformes(histograma, medidas, n):
    # Histograma de la muestra U(0,1) y su densidad teórica (f(u) = 1)
    figura, eje = plt.subplots(figsize=(10, 5))
    barras(eje, histograma, "tab:blue", "Histograma de la muestra")
    eje.plot([0, 1], [1, 1], color="red", linewidth=2, label="Densidad teórica f(u) = 1")
    eje.set_ylim(0, max(1.3, max(histograma.densidades()) * 1.15))
    eje.set_xlabel("u")
    eje.set_ylabel("Densidad")
    eje.set_title(f"Variables uniformes U(0,1), N = {n}\n"
                  f"media = {medidas.media_exp:.4f}, varianza = {medidas.var_exp:.4f}")
    eje.grid(True)
    eje.legend()
    guardar(figura, "histograma_uniforme.png")


def grafica_exponencial(histograma, tasa, medidas, n):
    # Histograma de la muestra exponencial y la curva de densidad teórica
    figura, eje = plt.subplots(figsize=(10, 5))
    barras(eje, histograma, "tab:blue", "Histograma de la muestra")
    limite = histograma.limites[-1]
    xs = [limite * i / 300 for i in range(301)]
    eje.plot(xs, [exponencial.densidad(x, tasa) for x in xs], color="red", linewidth=2,
             label=f"Densidad teórica f(x) = λ·e^(-λx), λ = {tasa:g}")
    eje.set_xlabel("x")
    eje.set_ylabel("Densidad")
    eje.set_title(f"Exponencial con Transformada Inversa, λ = {tasa:g}, N = {n}\n"
                  f"media = {medidas.media_exp:.4f} (teórica {medidas.media_teo:.4f}), "
                  f"varianza = {medidas.var_exp:.4f} (teórica {medidas.var_teo:.4f})")
    eje.grid(True)
    eje.legend()
    guardar(figura, "histograma_exponencial.png")


def grafica_transformada_inversa(uniformes, tasa, cantidad=10):
    # Curva F(x) = 1 - e^(-lambda x) y cómo cada u se convierte en x (primeros valores)
    us = uniformes[:cantidad]
    xs_puntos = exponencial.generar_exponenciales(us, tasa)
    limite = max(xs_puntos) * 1.1
    xs = [limite * i / 300 for i in range(301)]

    figura, eje = plt.subplots(figsize=(10, 5))
    eje.plot(xs, [1 - math.exp(-tasa * x) for x in xs], color="red", linewidth=2,
            label=f"F(x) = 1 - e^(-λx), λ = {tasa:g}")
    for i, (u, x) in enumerate(zip(us, xs_puntos)):
        eje.plot([0, x], [u, u], color="gray", linestyle=":", linewidth=1)    # de u hasta la curva
        eje.plot([x, x], [u, 0], color="gray", linestyle=":", linewidth=1)    # de la curva hasta x
        eje.plot(x, u, "o", color="tab:blue", label="Puntos (x, u)" if i == 0 else None)
    eje.set_xlim(0, limite)
    eje.set_ylim(0, 1.02)
    eje.set_xlabel("x")
    eje.set_ylabel("F(x) = u")
    eje.set_title(f"Transformada Inversa: cada u se convierte en x = -ln(1 - u) / λ\n"
                f"(primeros {len(us)} valores, λ = {tasa:g})")
    eje.grid(True)
    eje.legend(loc="lower right")
    guardar(figura, "transformada_inversa.png")


def grafica_comparacion(datos, n):
    # datos: [(tasa, Histograma)]. Un histograma y una curva teórica por cada lambda
    figura, eje = plt.subplots(figsize=(10, 5))
    for i, (tasa, histograma) in enumerate(datos):
        color = COLORES[i % len(COLORES)]
        barras(eje, histograma, color, f"λ = {tasa:g}", transparencia=0.35)
        limite = histograma.limites[-1]
        xs = [limite * j / 300 for j in range(301)]
        eje.plot(xs, [exponencial.densidad(x, tasa) for x in xs], color=color, linewidth=2)
    eje.set_xlabel("x")
    eje.set_ylabel("Densidad")
    eje.set_title(f"Distribución exponencial para distintos valores de λ (N = {n})\n"
                  "las líneas son la densidad teórica de cada λ")
    eje.grid(True)
    eje.legend()
    guardar(figura, "comparacion_lambda.png")


def mostrar():
    try:
        plt.show()
    except Exception:
        pass
