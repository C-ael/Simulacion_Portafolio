# Práctica 08: Generación de variables aleatorias con la Transformada Inversa

Se generan variables aleatorias uniformes y exponenciales con el método de la Transformada Inversa, se comparan con sus distribuciones teóricas (histograma, densidad, media y varianza) y se observa cómo cambia la distribución exponencial al modificar λ. El mismo programa está en Python y en Java.

| | |
|---|---|
| Asignatura | Simulación, ciclo 5 (Carrera de Computación, UNL) |
| Docente | José O. Guamán Q. |
| Estudiante | Cael Alejandro Soto Castillo |
| Práctica | 08: Generación de variables aleatorias mediante el método de Transformada Inversa |

**Contenido:** [1. Descripción](#1-descripción) · [2. Tecnologías](#2-tecnologías) · [3. Instalación y ejecución](#3-instalación-y-ejecución) · [4. Uso](#4-uso) · [5. Configuración](#5-configuración) · [6. Estructura](#6-estructura-del-proyecto) · [7. Información adicional](#7-información-adicional)

---

## 1. Descripción

La Transformada Inversa genera una variable aleatoria con una distribución dada a partir de un número uniforme U en (0, 1):

```text
X = F⁻¹(U)        (F es la función de distribución acumulada de X)
```

Para la distribución exponencial con tasa λ (λ > 0):

```text
f(x) = λ · e^(−λx)         densidad,  x ≥ 0
F(x) = 1 − e^(−λx)         distribución acumulada
X    = −ln(1 − U) / λ      función inversa (se despeja x de F)

media teórica    = 1 / λ
varianza teórica = 1 / λ²
```

El programa sigue los cinco algoritmos de la guía:

1. **Variables uniformes.** Genera N = 10 000 números U(0,1) con un generador congruencial lineal propio, calcula su media y su varianza y construye el histograma.
2. **Transformada Inversa.** Con λ = 0.5 transforma cada U en un valor exponencial y muestra los primeros 10 valores y la cantidad de datos generados.
3. **Histograma y comparación teórica.** Dibuja el histograma de la muestra exponencial con la curva de la densidad teórica.
4. **Medidas estadísticas.** Compara la media y la varianza experimentales con las teóricas y calcula el error porcentual de cada una.
5. **Distintos valores de λ.** Repite la transformación con λ = 0.5, 1.0 y 2.0 sobre los mismos números uniformes y dibuja los histogramas en una gráfica comparativa.

Los parámetros que usa el generador y la guía están en la sección [5. Configuración](#5-configuración). Además, el programa de Python lee los archivos que genera el de Java y comprueba que los dos obtienen exactamente lo mismo.

## 2. Tecnologías

| Herramienta | Versión | Para qué se usa |
|---|---|---|
| Python | 3.8 o posterior | Los cinco algoritmos, la comparación con Java y las gráficas. |
| Matplotlib | ver `requirements.txt` | Histogramas y curvas. |
| Java (JDK) | 11 o posterior | Los cinco algoritmos. Solo biblioteca estándar. |
| MVC | | Organización del código en modelo, vista y controlador, en los dos lenguajes. |

## 3. Instalación y ejecución

Pensado para Ubuntu. Instala el JDK y las dependencias de Python:

```bash
sudo apt install default-jdk python3-venv

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Opción rápida.** Desde la raíz del proyecto, un solo comando compila y ejecuta Java y después Python:

```bash
./ejecutar.sh
```

Si no te deja ejecutarlo, dale permiso con `chmod +x ejecutar.sh`.

**Paso a paso.** Python lee los archivos que genera Java, así que Java va primero:

```bash
javac -encoding UTF-8 -d java/build $(find java/src -name "*.java")
java -cp java/build Main
python3 python/main.py
```

Java se ejecuta desde la raíz del proyecto, porque guarda los archivos en `resultados/`. Cada ejecución reemplaza los archivos anteriores. Todo tarda un par de segundos.

## 4. Uso

Al ejecutar `./ejecutar.sh` pasa esto:

1. **Java** hace los cinco algoritmos, muestra los resultados en consola y guarda tres archivos en `resultados/`: `medidas_java.csv` (media y varianza), `histogramas_java.csv` (frecuencias) y `primeros_java.csv` (los primeros 10 valores).
2. **Python** hace lo mismo con su propio código y guarda sus tres archivos (`*_python.csv`).
3. Python lee los archivos de Java y muestra una tabla que indica si obtuvo lo mismo: media, varianza, primeros 10 valores y frecuencias de los histogramas.
4. Python guarda cuatro gráficas en `graficas/` y las muestra en pantalla, una por una: cierra cada ventana para ver la siguiente. Si no hay pantalla (por ejemplo, por SSH), solo las guarda.

En consola cada parte aparece numerada como en la guía:

| Parte de la consola | Qué muestra |
|---|---|
| 1. Variables uniformes | Primeros valores, media y varianza (con su error), y la tabla de frecuencias del histograma. |
| 2. Transformada Inversa | Cantidad de datos, y los primeros 10 valores de `u` con su `x`. |
| 3 y 4. Histograma y medidas | Media y varianza experimentales y teóricas, error porcentual, y qué porcentaje de valores es menor que la media. |
| 5. Distintos lambda | La tabla de la guía (media y varianza teóricas y experimentales) con el error porcentual. |

Si ejecutas Python sin haber ejecutado Java, muestra solo sus resultados y avisa que falta la comparación.

## 5. Configuración

Todo está al inicio de cada controlador:

| Parámetro | Valor | Dónde cambiarlo |
|---|---:|---|
| Cantidad de números | 10 000 | `N` |
| Semilla | 12345 | `SEMILLA` |
| λ de la Transformada Inversa | 0.5 | `LAMBDA` |
| λ que se comparan (parte 5) | 0.5, 1.0, 2.0 | `TASAS` |
| Intervalos del histograma de U | 10 | `INTERVALOS_UNIFORME` |
| Intervalos del histograma exponencial | 40 | `INTERVALOS_EXPONENCIAL` |
| Parámetros del LCG (a, c, m) | 1664525, 1013904223, 2³² | `A`, `C`, `M` |

- Python: `python/controlador/controlador.py`
- Java: `java/src/controlador/Controlador.java`

Si cambias un valor, cámbialo en los dos archivos; si no, los lenguajes harán experimentos distintos y la comparación dará "no". En Java hay que volver a compilar. `TASAS` puede tener los valores que quieras (la gráfica comparativa se adapta). En Python, `INTERVALOS_COMPARACION` controla los intervalos de esa gráfica.

El programa revisa los valores antes de empezar y, si alguno no sirve, avisa y sigue sin caerse:

- Una tasa λ que no sea mayor que 0 (en `LAMBDA` o en `TASAS`) se ignora, y el resto de la práctica continúa.
- Si `N` no es un entero entre 1 y 5 000 000, la semilla es negativa o los parámetros del LCG no son válidos, muestra el motivo y termina.
- Si el número de intervalos no es un entero entre 1 y 1000, usa el valor por defecto.

La semilla es fija, así que cada ejecución da exactamente los mismos números.

## 6. Estructura del proyecto

```text
practica08-transformada-inversa/
├── README.md
├── .gitignore
├── requirements.txt
├── ejecutar.sh
├── python/
│   ├── main.py
│   ├── modelo/
│   │   ├── generador_lcg.py
│   │   ├── uniforme.py
│   │   ├── exponencial.py
│   │   ├── estadisticas.py
│   │   ├── histograma.py
│   │   └── comparador.py
│   ├── vista/
│   │   ├── consola.py
│   │   ├── archivo_csv.py
│   │   └── graficas.py
│   └── controlador/
│       └── controlador.py
├── java/
│   └── src/
│       ├── Main.java
│       ├── modelo/
│       │   ├── GeneradorLCG.java
│       │   ├── Uniforme.java
│       │   ├── Exponencial.java
│       │   ├── Estadisticas.java
│       │   ├── Medidas.java
│       │   └── Histograma.java
│       ├── vista/
│       │   ├── Consola.java
│       │   └── ArchivoCsv.java
│       └── controlador/
│           └── Controlador.java
├── resultados/
│   ├── medidas_java.csv
│   ├── medidas_python.csv
│   ├── histogramas_java.csv
│   ├── histogramas_python.csv
│   ├── primeros_java.csv
│   └── primeros_python.csv
├── graficas/
│   ├── histograma_uniforme.png
│   ├── transformada_inversa.png
│   ├── histograma_exponencial.png
│   └── comparacion_lambda.png
└── docs/
```

| Parte | Python | Java |
|---|---|---|
| Generador LCG: X(n+1) = (a·X(n) + c) mod m | `modelo/generador_lcg.py` | `modelo/GeneradorLCG.java` |
| Variables uniformes (algoritmo 1) | `modelo/uniforme.py` | `modelo/Uniforme.java` |
| Transformada Inversa exponencial (algoritmo 2) | `modelo/exponencial.py` | `modelo/Exponencial.java` |
| Media, varianza y error porcentual (algoritmo 4) | `modelo/estadisticas.py` (clase `Medidas`) | `modelo/Estadisticas.java` y `modelo/Medidas.java` |
| Histograma (algoritmo 3) | `modelo/histograma.py` | `modelo/Histograma.java` |
| Leer y comparar con Java | `modelo/comparador.py` | no tiene |
| Salida por consola | `vista/consola.py` | `vista/Consola.java` |
| Guardar CSV | `vista/archivo_csv.py` | `vista/ArchivoCsv.java` |
| Gráficas | `vista/graficas.py` | no tiene |
| Orden de los pasos y parámetros | `controlador/controlador.py` | `controlador/Controlador.java` |

El flujo en los dos lenguajes es `Main → controlador → modelo → vista`. La carpeta `docs/` es para el informe. `java/build/` y `venv/` son locales y no se suben.

## 7. Información adicional

### Resultados (semilla 12345, N = 10 000)

**Variables uniformes** (los dos lenguajes dan exactamente lo mismo):

| Medida | Experimental | Teórica | Error porcentual |
|---|---:|---:|---:|
| Media | 0.498770 | 0.500000 | 0.2460 % |
| Varianza | 0.083012 | 0.083333 | 0.3859 % |

Frecuencias del histograma (10 intervalos, se esperan 1 000 en cada uno): 1016, 993, 1049, 940, 949, 1063, 1014, 1016, 984 y 976.

**Exponencial con distintos λ** (tabla de la guía, con los mismos 10 000 números uniformes):

| λ | Media teórica | Media experimental | Error | Varianza teórica | Varianza experimental | Error |
|---:|---:|---:|---:|---:|---:|---:|
| 0.5 | 2.0000 | 1.9858 | 0.709 % | 4.0000 | 3.9535 | 1.162 % |
| 1.0 | 1.0000 | 0.9929 | 0.709 % | 1.0000 | 0.9884 | 1.162 % |
| 2.0 | 0.5000 | 0.4965 | 0.709 % | 0.2500 | 0.2471 | 1.162 % |

Con λ = 0.5, el 63.39 % de los valores es menor que la media (1/λ); el valor teórico es 1 − e⁻¹ = 63.21 %.

### Gráficas

| Archivo | Qué muestra | Para qué sirve al explicar |
|---|---|---|
| `histograma_uniforme.png` | Histograma de los 10 000 números U(0,1) con la línea de la densidad teórica f(u) = 1. | Que el generador reparte los valores de forma pareja entre 0 y 1. |
| `histograma_exponencial.png` | Histograma de la muestra exponencial (λ = 0.5) con la curva teórica λ·e^(−λx). | Que la Transformada Inversa produce la forma exponencial: muchos valores cerca de cero y una cola larga. |
| `comparacion_lambda.png` | Los histogramas de λ = 0.5, 1.0 y 2.0 con su curva teórica, en una sola gráfica. | Cómo cambia la distribución al modificar λ: mientras mayor es λ, más se concentran los valores cerca de cero. |
| `transformada_inversa.png` | La curva F(x) = 1 − e^(−λx) (λ = 0.5) y, para los primeros 10 valores, cómo cada u se lleva hasta la curva y se baja hasta x. | Cómo funciona la Transformada Inversa: los u pequeños dan x cerca de cero y se necesitan u muy cercanos a 1 para obtener valores grandes. |

### Limitaciones y observaciones

- La media y la varianza experimentales no coinciden exactamente con las teóricas porque se calculan con una muestra finita; el error porcentual muestra qué tan lejos quedan.
- En la parte 5 se usan los mismos números uniformes para los tres λ, como pide el algoritmo. Como cada x es la misma transformación dividida entre λ, la muestra de λ = 2 es la de λ = 0.5 dividida entre 4. Por eso el error porcentual es idéntico en los tres casos (0.709 % y 1.162 %).
- En los histogramas, cada barra muestra la densidad promedio de su intervalo, mientras que la curva teórica es el valor puntual de f(x). Por eso la primera barra queda un poco por debajo de la curva, que es más alta en x = 0.
- La varianza es la poblacional (se divide entre N, no entre N − 1). Con N = 10 000 la diferencia es mínima.
- En la gráfica comparativa se muestran los valores hasta 6/λ mínimo (para λ = 0.5, hasta 12); los pocos valores mayores no se dibujan, pero sí se cuentan en la densidad.
- Python y Java usan el mismo generador (LCG propio) programado igual, por eso dan los mismos números. Los valores se comparan con una tolerancia de 1e-8 porque los CSV guardan 12 decimales.
- Una media o una varianza cercanas a la teórica no demuestran que el generador sea aleatorio; solo indican que la muestra se comporta como la distribución esperada.
