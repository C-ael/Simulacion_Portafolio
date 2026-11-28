# Práctica 09: Generación de variables aleatorias con el método de aceptación-rechazo de Von Neumann

Se generan variables aleatorias que siguen una distribución objetivo f(x) usando una distribución propuesta g(x) fácil de muestrear. Se cuentan los candidatos aceptados y rechazados, se calcula la eficiencia del método y se compara con la teórica 1/M. El mismo programa está en Python y en Java.

| | |
|---|---|
| Asignatura | Simulación, ciclo 5 (Carrera de Computación, UNL) |
| Docente | José O. Guamán Q. |
| Estudiante | Cael Alejandro Soto Castillo |
| Práctica | 09: Generación de variables aleatorias mediante el método de aceptación-rechazo de Von Neumann |

**Contenido:** [1. Descripción](#1-descripción) · [2. Tecnologías](#2-tecnologías) · [3. Instalación y ejecución](#3-instalación-y-ejecución) · [4. Uso](#4-uso) · [5. Configuración](#5-configuración) · [6. Estructura](#6-estructura-del-proyecto) · [7. Información adicional](#7-información-adicional)

---

## 1. Descripción

Se quiere generar valores con densidad f(x), pero no se sabe invertir su distribución acumulada. El método usa otra densidad g(x) de la que sí se pueden generar valores y una constante M tal que f(x) ≤ M·g(x) para todo x:

```text
1. Generar un candidato X con densidad g(x).
2. Generar U uniforme en (0, 1).
3. Si U ≤ f(X) / (M·g(X))  →  aceptar X.   Si no  →  rechazar X.

Eficiencia experimental   E  = (NA / NG) · 100      NA: aceptados,  NG: candidatos generados
Eficiencia teórica        ET = (1 / M) · 100
```

El programa resuelve tres problemas, todos en el intervalo [0, 1]:

| Clave | Objetivo f(x) | Propuesta g(x) | M | Criterio de aceptación | ET | Origen |
|---|---|---|---:|---|---:|---|
| `f1` | 2x | 1 (uniforme) | 2 | U ≤ X | 50 % | Parte principal de la guía |
| `f2` | 3x² | 1 (uniforme) | 3 | U ≤ X² | 33.33 % | Actividad complementaria de la guía |
| `f3` | 3x² | 2x | 3/2 | U ≤ X | 66.67 % | Experimento extra: cambia solo la propuesta de `f2` |

En `f3` el candidato se genera con la Transformada Inversa de la práctica anterior (X = √U tiene densidad 2x). Sirve para ver cómo la elección de la propuesta cambia la eficiencia.

Cada problema se simula con N = 1 000, 5 000 y 10 000 candidatos. Por cada simulación se registran aceptados, rechazados y eficiencia (la tabla de la guía), y además la media y la varianza de los valores aceptados y la prueba de Kolmogorov-Smirnov contra la distribución objetivo. Los parámetros están en la sección [5. Configuración](#5-configuración). El programa de Python también lee los archivos que genera el de Java y comprueba que los dos obtienen exactamente lo mismo.

## 2. Tecnologías

| Herramienta | Versión | Para qué se usa |
|---|---|---|
| Python | 3.8 o posterior | El algoritmo, las estadísticas, la comparación con Java y las gráficas. |
| Matplotlib | ver `requirements.txt` | Gráficas. |
| Java (JDK) | 11 o posterior | El algoritmo y las estadísticas. Solo biblioteca estándar. |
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

1. **Java** simula los tres problemas con los tres tamaños, muestra los resultados en consola y guarda dos archivos en `resultados/`: `ejecuciones_java.csv` (aceptados, rechazados, media y varianza) y `histogramas_java.csv` (frecuencias de los aceptados).
2. **Python** hace lo mismo con su propio código y guarda `ejecuciones_python.csv` y `histogramas_python.csv`.
3. Python muestra una tabla que indica si obtuvo lo mismo que Java: conteos, media y varianza, y frecuencias del histograma.
4. Python guarda cuatro gráficas en `graficas/` y las muestra en pantalla, cada una en su ventana (el programa termina al cerrarlas). Si no hay pantalla (por ejemplo, por SSH), solo las guarda.

En consola, para cada problema aparece:

| Parte de la consola | Qué muestra |
|---|---|
| Objetivo, propuesta y M | La eficiencia teórica 1/M del problema. |
| Primeros 10 candidatos (solo `f1`) | X, U, f(X), M·g(X), R = f(X)/(M·g(X)) y la decisión de cada uno: el algoritmo paso a paso. |
| Aceptados, rechazados y eficiencia | La tabla de la guía para N = 1 000, 5 000 y 10 000, con la eficiencia teórica, su diferencia y el error estándar. |
| Calidad de los valores aceptados | Media y varianza experimentales y teóricas, estadístico D de Kolmogorov-Smirnov, su valor crítico y si la muestra ajusta. |

Si ejecutas Python sin haber ejecutado Java, muestra solo sus resultados y avisa que falta la comparación.

## 5. Configuración

Todo está al inicio de cada controlador:

| Parámetro | Valor | Dónde cambiarlo |
|---|---:|---|
| Candidatos de cada simulación | 1 000, 5 000, 10 000 | `TAMANOS` |
| Semilla | 12345 | `SEMILLA` |
| Intervalos de los histogramas | 20 | `INTERVALOS` |
| Parámetros del LCG (a, c, m) | 1664525, 1013904223, 2³² | `A`, `C`, `M` |

- Python: `python/controlador/controlador.py`
- Java: `java/src/controlador/Controlador.java`

Las distribuciones y sus constantes M están en `modelo/problema.py` (Python) y `modelo/Problema.java` (Java).

Si cambias un valor, cámbialo en los dos archivos; si no, los lenguajes harán experimentos distintos y la comparación dará "no". En Java hay que volver a compilar. `TAMANOS` puede tener los tamaños que quieras (las tablas y las gráficas se adaptan); el más pequeño se usa en la gráfica de puntos y el más grande en la de eficiencia.

El programa revisa los valores antes de empezar y, si alguno no sirve, avisa y sigue sin caerse:

- Un tamaño que no sea un entero entre 1 y 2 000 000 se ignora (los repetidos también).
- Si no queda ningún tamaño válido, la semilla es negativa o los parámetros del LCG no son válidos, muestra el motivo y termina.
- Si el número de intervalos no es un entero entre 1 y 1000, usa 20.
- Antes de simular, cada problema comprueba que f(x) ≤ M·g(x) en 1000 puntos de (0, 1]; si una M no sirve, ese problema se omite con un aviso.

La semilla es fija, así que cada ejecución da exactamente los mismos números.

## 6. Estructura del proyecto

```text
practica09-aceptacion-rechazo/
├── README.md
├── .gitignore
├── requirements.txt
├── ejecutar.sh
├── python/
│   ├── main.py
│   ├── modelo/
│   │   ├── generador_lcg.py
│   │   ├── problema.py
│   │   ├── aceptacion_rechazo.py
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
│       │   ├── Problema.java
│       │   ├── AceptacionRechazo.java
│       │   ├── Resultado.java
│       │   ├── Estadisticas.java
│       │   └── Histograma.java
│       ├── vista/
│       │   ├── Consola.java
│       │   └── ArchivoCsv.java
│       └── controlador/
│           └── Controlador.java
├── resultados/
│   ├── ejecuciones_java.csv
│   ├── ejecuciones_python.csv
│   ├── histogramas_java.csv
│   └── histogramas_python.csv
├── graficas/
│   ├── aceptacion_rechazo.png
│   ├── histogramas_por_n.png
│   ├── eficiencia_vs_n.png
│   └── comparacion_propuesta.png
└── docs/
```

| Parte | Python | Java |
|---|---|---|
| Generador LCG: X(n+1) = (a·X(n) + c) mod m | `modelo/generador_lcg.py` | `modelo/GeneradorLCG.java` |
| Densidades f y g, constante M, generación del candidato | `modelo/problema.py` | `modelo/Problema.java` |
| Algoritmo de aceptación-rechazo (pasos 5.1 a 5.6) | `modelo/aceptacion_rechazo.py` | `modelo/AceptacionRechazo.java` y `modelo/Resultado.java` |
| Eficiencia, media, varianza, Kolmogorov-Smirnov | `modelo/estadisticas.py` (clase `Resumen`) | `modelo/Estadisticas.java` y `modelo/Resultado.java` |
| Histograma de los aceptados | `modelo/histograma.py` | `modelo/Histograma.java` |
| Leer y comparar con Java | `modelo/comparador.py` | no tiene |
| Salida por consola | `vista/consola.py` | `vista/Consola.java` |
| Guardar CSV | `vista/archivo_csv.py` | `vista/ArchivoCsv.java` |
| Gráficas | `vista/graficas.py` | no tiene |
| Orden de los pasos y parámetros | `controlador/controlador.py` | `controlador/Controlador.java` |

El flujo en los dos lenguajes es `Main → controlador → modelo → vista`. La carpeta `docs/` es para el informe. `java/build/` y `venv/` son locales y no se suben.

## 7. Información adicional

### Resultados (semilla 12345; Python y Java dan exactamente lo mismo)

**Problema `f1`: f(x) = 2x, M = 2** (tabla de la guía; eficiencia teórica 50 %):

| Candidatos | Aceptados | Rechazados | Eficiencia | Diferencia con 50 % | Error estándar |
|---:|---:|---:|---:|---:|---:|
| 1 000 | 511 | 489 | 51.10 % | +1.10 | 1.58 |
| 5 000 | 2 468 | 2 532 | 49.36 % | −0.64 | 0.71 |
| 10 000 | 4 943 | 5 057 | 49.43 % | −0.57 | 0.50 |

**Problema `f2`: f(x) = 3x², M = 3** (actividad complementaria; eficiencia teórica 33.33 %):

| Candidatos | Aceptados | Rechazados | Eficiencia | Diferencia con 33.33 % | Error estándar |
|---:|---:|---:|---:|---:|---:|
| 1 000 | 343 | 657 | 34.30 % | +0.97 | 1.49 |
| 5 000 | 1 691 | 3 309 | 33.82 % | +0.49 | 0.67 |
| 10 000 | 3 330 | 6 670 | 33.30 % | −0.03 | 0.47 |

**Problema `f3`: f(x) = 3x² con g(x) = 2x, M = 3/2** (eficiencia teórica 66.67 %):

| Candidatos | Aceptados | Rechazados | Eficiencia | Diferencia con 66.67 % | Error estándar |
|---:|---:|---:|---:|---:|---:|
| 1 000 | 677 | 323 | 67.70 % | +1.03 | 1.49 |
| 5 000 | 3 321 | 1 679 | 66.42 % | −0.25 | 0.67 |
| 10 000 | 6 607 | 3 393 | 66.07 % | −0.60 | 0.47 |

(Diferencia y error estándar en puntos porcentuales. El error estándar es 100·√(p(1−p)/N) con p = 1/M.)

**Media, varianza y ajuste de los valores aceptados** (N = 10 000):

| Problema | Media exp. | Media teórica | Varianza exp. | Varianza teórica | D de K-S | Valor crítico (5 %) |
|---|---:|---:|---:|---:|---:|---:|
| `f1` | 0.6650 | 0.6667 | 0.05477 | 0.05556 | 0.0116 | 0.0193 |
| `f2` | 0.7465 | 0.7500 | 0.03709 | 0.03750 | 0.0181 | 0.0236 |
| `f3` | 0.7496 | 0.7500 | 0.03686 | 0.03750 | 0.0082 | 0.0167 |

En todos los casos el estadístico D queda por debajo del valor crítico, así que no se rechaza que los valores aceptados sigan la distribución objetivo.

### Gráficas

| Archivo | Qué muestra | Para qué sirve al explicar |
|---|---|---|
| `aceptacion_rechazo.png` | Para cada problema, los candidatos de la simulación más pequeña como puntos (X, U·M·g(X)), con la curva f(x) y la envolvente M·g(x). Los aceptados (verde) quedan debajo de la curva; los rechazados (rojo), entre la curva y la envolvente. | Ver por qué se rechaza: es la idea geométrica del método. La proporción de verdes es la eficiencia. |
| `histogramas_por_n.png` | Histograma de los aceptados con la curva f(x), un renglón por problema y una columna por tamaño (1 000, 5 000, 10 000). | Ver que los aceptados siguen la distribución objetivo y que el ajuste mejora con N. |
| `eficiencia_vs_n.png` | La eficiencia acumulada conforme se generan candidatos (escala logarítmica), la eficiencia teórica 1/M y una franja de ±2 errores estándar. | Ver cómo la eficiencia experimental se estabiliza en 1/M al crecer N. |
| `comparacion_propuesta.png` | Para f(x) = 3x²: las envolventes de g(x) = 1 y de g(x) = 2x con la zona de rechazo sombreada, y la eficiencia teórica y experimental de cada una. | Ver cómo una propuesta más parecida a f(x) rechaza menos candidatos (66.7 % frente a 33.3 %). |

### Limitaciones y observaciones

- La eficiencia experimental no coincide exactamente con 1/M porque se calcula con una muestra finita; el error estándar indica qué diferencia es normal. En las nueve simulaciones la diferencia quedó dentro de 2 errores estándar.
- Cada simulación empieza con la misma semilla, así que la de 1 000 candidatos es el inicio de la de 10 000. Por eso las simulaciones de distinto tamaño no son independientes entre sí: sirven para ver la convergencia, no para promediar. Por la misma razón `f1` y `f2` usan los mismos pares (X, U) y solo cambia el criterio de aceptación.
- En cada candidato se generan primero X y después U, como en la guía. En `f3` X se obtiene con √U, que consume un número uniforme igual que en `f1` y `f2`.
- En los histogramas, cada barra muestra la densidad promedio de su intervalo, mientras que la curva es el valor puntual de f(x); donde f crece rápido (cerca de x = 1 en f(x) = 3x²) la barra queda un poco por debajo de la curva.
- La varianza es la poblacional (se divide entre N, donde N es la cantidad de valores aceptados).
- La prueba de Kolmogorov-Smirnov usa el valor crítico 1.36/√n (5 %), válido para n grande, con n igual a la cantidad de aceptados.
- Python y Java usan el mismo generador (LCG propio) programado igual, por eso dan los mismos números. Los valores se comparan con una tolerancia de 1e-8 porque los CSV guardan 12 decimales.
- La guía menciona NumPy y SciPy entre las herramientas; este proyecto solo usa Matplotlib, y la prueba de Kolmogorov-Smirnov está programada a mano.
