package controlador;

import modelo.Estadisticas;
import modelo.Exponencial;
import modelo.GeneradorLCG;
import modelo.Histograma;
import modelo.Medidas;
import modelo.Uniforme;
import vista.ArchivoCsv;
import vista.Consola;

import java.io.IOException;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

// Controlador: sigue los pasos de la guía y le pasa los resultados a la vista
public class Controlador {

    private static final int N = 10000;                         // cantidad de números a generar (guía: 10 000)
    private static final long SEMILLA = 12345L;
    private static final double LAMBDA = 0.5;                   // tasa de la Transformada Inversa (guía: 0.5)
    private static final double[] TASAS = {0.5, 1.0, 2.0};      // tasas que se comparan en la parte 5 (guía)
    private static final int INTERVALOS_UNIFORME = 10;          // intervalos del histograma de U
    private static final int INTERVALOS_EXPONENCIAL = 40;       // intervalos del histograma de la exponencial
    private static final long A = 1664525L;                     // parámetros del LCG
    private static final long C = 1013904223L;
    private static final long M = 1L << 32;
    private static final int MAXIMO_N = 5000000;                // tope para no quedarse sin memoria

    private static final String CARPETA = "resultados/";

    private String clave(String distribucion, double tasa) {
        return distribucion + "," + tasa;
    }

    public void ejecutar() {
        Consola consola = new Consola();
        try {
            correr(consola);
        } catch (Exception error) {
            consola.mostrarMensaje("Ocurrió un error inesperado: " + error);
        }
    }

    private void correr(Consola consola) {
        // Revisión de parámetros: lo que no sirve se avisa y se descarta, para que no se caiga
        if (N < 1 || N > MAXIMO_N) {
            consola.mostrarMensaje("N debe ser un entero entre 1 y " + MAXIMO_N + " (ahora es " + N + ").");
            return;
        }
        if (SEMILLA < 0) {
            consola.mostrarMensaje("La semilla debe ser un entero mayor o igual que 0 (ahora es " + SEMILLA + ").");
            return;
        }
        if (A < 1 || C < 0 || M < 2 || A > (Long.MAX_VALUE - C) / M) {
            consola.mostrarMensaje("Los parámetros A, C, M del LCG no son válidos: deben ser enteros, "
                    + "A >= 1, C >= 0, M >= 2 y A·M + C menor que 2^63.");
            return;
        }
        int intervalosU = INTERVALOS_UNIFORME;
        if (intervalosU < 1 || intervalosU > 1000) {
            consola.mostrarMensaje("INTERVALOS_UNIFORME debe estar entre 1 y 1000: se usa 10.");
            intervalosU = 10;
        }
        int intervalosX = INTERVALOS_EXPONENCIAL;
        if (intervalosX < 1 || intervalosX > 1000) {
            consola.mostrarMensaje("INTERVALOS_EXPONENCIAL debe estar entre 1 y 1000: se usa 40.");
            intervalosX = 40;
        }
        Double tasa = LAMBDA;
        if (!Exponencial.esTasaValida(LAMBDA)) {
            consola.mostrarMensaje("LAMBDA debe ser un número mayor que 0 (ahora es " + LAMBDA + "): "
                    + "se omite la parte de la Transformada Inversa principal.");
            tasa = null;
        }
        List<Double> tasasValidas = new ArrayList<>();
        for (double t : TASAS) {
            if (!Exponencial.esTasaValida(t)) {
                consola.mostrarMensaje("Se ignora la tasa " + t + ": lambda debe ser un número mayor que 0.");
            } else if (!tasasValidas.contains(t)) {
                tasasValidas.add(t);
            }
        }
        if (tasasValidas.isEmpty()) {
            consola.mostrarMensaje("No hay tasas válidas en TASAS: se omite la comparación de lambda.");
        }
        double[] tasas = new double[tasasValidas.size()];
        for (int i = 0; i < tasas.length; i++) {
            tasas[i] = tasasValidas.get(i);
        }

        consola.mostrarInicio(N, SEMILLA, tasa, tasas);

        // Algoritmo 1: variables uniformes
        double[] uniformes = Uniforme.generarUniformes(new GeneradorLCG(A, C, M, SEMILLA), N);
        Medidas medidasU = new Medidas(uniformes, Uniforme.mediaTeorica(), Uniforme.varianzaTeorica());
        Histograma histogramaU = new Histograma(uniformes, intervalosU, 0.0, 1.0);
        consola.mostrarUniformes(uniformes, medidasU, histogramaU);
        Map<String, Medidas> medidas = new LinkedHashMap<>();
        Map<String, Histograma> histogramas = new LinkedHashMap<>();
        medidas.put(clave("uniforme", 0.0), medidasU);
        histogramas.put(clave("uniforme", 0.0), histogramaU);

        // Algoritmos 2, 3 y 4: Transformada Inversa, histograma y medidas con el lambda principal
        double[] exponenciales = null;
        if (tasa != null) {
            exponenciales = Exponencial.generarExponenciales(uniformes, tasa);
            consola.mostrarTransformada(uniformes, exponenciales, tasa);
            Medidas medidasX = new Medidas(exponenciales, Exponencial.mediaTeorica(tasa), Exponencial.varianzaTeorica(tasa));
            Histograma histogramaX = new Histograma(exponenciales, intervalosX, 0.0, Estadisticas.maximo(exponenciales));
            consola.mostrarMedidas(tasa, medidasX, Estadisticas.proporcionMenor(exponenciales, 1 / tasa));
            medidas.put(clave("exponencial", tasa), medidasX);
            histogramas.put(clave("exponencial", tasa), histogramaX);
        }

        // Algoritmo 5: la misma muestra uniforme con distintos lambda
        if (tasas.length > 0) {
            Medidas[] porTasa = new Medidas[tasas.length];
            for (int i = 0; i < tasas.length; i++) {
                double[] x = Exponencial.generarExponenciales(uniformes, tasas[i]);
                porTasa[i] = new Medidas(x, Exponencial.mediaTeorica(tasas[i]), Exponencial.varianzaTeorica(tasas[i]));
                medidas.put(clave("exponencial", tasas[i]), porTasa[i]);
            }
            consola.mostrarTablaLambda(tasas, porTasa);
        }

        try {
            ArchivoCsv archivoCsv = new ArchivoCsv();
            archivoCsv.guardarMedidas(CARPETA + "medidas_java.csv", medidas, N);
            archivoCsv.guardarHistogramas(CARPETA + "histogramas_java.csv", histogramas);
            if (exponenciales != null) {
                archivoCsv.guardarPrimeros(CARPETA + "primeros_java.csv", uniformes, exponenciales);
            }
            consola.mostrarMensaje("Resultados guardados en la carpeta resultados/. "
                    + "Ahora ejecuta el programa Python para compararlos y ver las gráficas.");
        } catch (IOException error) {
            consola.mostrarMensaje("No se pudieron guardar los CSV: " + error.getMessage());
        }
    }
}
