package controlador;

import modelo.AceptacionRechazo;
import modelo.GeneradorLCG;
import modelo.Histograma;
import modelo.Problema;
import modelo.Resultado;
import vista.ArchivoCsv;
import vista.Consola;

import java.io.IOException;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;

// Controlador: sigue los pasos de la guía y le pasa los resultados a la vista
public class Controlador {

    // Parámetros (deben ser iguales a los del controlador de Python)
    private static final int[] TAMANOS = {1000, 5000, 10000};     // guía: 1 000, 5 000 y 10 000 candidatos
    private static final long SEMILLA = 12345;
    private static final int INTERVALOS = 20;                      // intervalos de los histogramas
    private static final long A = 1664525L;                        // parámetros del LCG
    private static final long C = 1013904223L;
    private static final long M = 4294967296L;                     // 2^32
    private static final int MAXIMO_N = 2000000;                   // tope para no quedarse sin memoria

    private static final String CARPETA_RESULTADOS = "resultados";

    private final Consola consola = new Consola();

    public void ejecutar() {
        try {
            correr();
        } catch (Exception error) {
            consola.mostrarMensaje("Ocurrió un error inesperado: " + error.getMessage());
        }
    }

    private void correr() {
        // Revisión de parámetros: lo que no sirve se avisa y se descarta, para que el programa no se caiga
        if (SEMILLA < 0) {
            consola.mostrarMensaje("La semilla debe ser un entero mayor o igual que 0 (ahora es " + SEMILLA + ").");
            return;
        }
        if (A < 1 || C < 0 || M < 2 || A > (Long.MAX_VALUE - C) / M) {
            consola.mostrarMensaje("Los parámetros A, C, M del LCG no son válidos: deben ser enteros, "
                    + "A >= 1, C >= 0, M >= 2 y A·M + C menor que 2^63 (para que Python dé lo mismo).");
            return;
        }
        TreeSet<Integer> validos = new TreeSet<>();
        for (int n : TAMANOS) {
            if (n < 1 || n > MAXIMO_N) {
                consola.mostrarMensaje("Se ignora el tamaño " + n + ": debe ser un entero entre 1 y " + MAXIMO_N + ".");
            } else {
                validos.add(n);
            }
        }
        if (validos.isEmpty()) {
            consola.mostrarMensaje("No hay tamaños válidos en TAMANOS: no hay nada que simular.");
            return;
        }
        List<Integer> tamanos = new ArrayList<>(validos);
        int intervalos = INTERVALOS;
        if (intervalos < 1 || intervalos > 1000) {
            consola.mostrarMensaje("INTERVALOS debe ser un entero entre 1 y 1000: se usa 20.");
            intervalos = 20;
        }

        List<Problema> problemas = new ArrayList<>();
        for (Problema problema : Problema.values()) {
            if (problema.cotaValida()) {
                problemas.add(problema);
            } else {
                consola.mostrarMensaje("Se omite " + problema.clave + ": M = " + problema.cota + " no cumple f(x) <= M·g(x).");
            }
        }
        if (problemas.isEmpty()) {
            return;
        }
        consola.mostrarInicio(tamanos, SEMILLA, problemas, intervalos);

        Map<String, Resultado> resultados = new LinkedHashMap<>();
        Map<String, Histograma> histogramas = new LinkedHashMap<>();
        AceptacionRechazo algoritmo = new AceptacionRechazo();
        for (Problema problema : problemas) {
            consola.mostrarProblema(problema);
            for (int n : tamanos) {
                // Cada simulación empieza con la misma semilla, así la de 1 000 es el inicio de la de 10 000
                Resultado resultado = algoritmo.simular(problema, n, new GeneradorLCG(A, C, M, SEMILLA));
                String clave = problema.clave + "," + n;
                resultados.put(clave, resultado);
                histogramas.put(clave, new Histograma(resultado.aceptados, intervalos, 0.0, 1.0));
                consola.mostrarFila(resultado);
            }
            consola.mostrarFinProblema();
        }

        ArchivoCsv archivo = new ArchivoCsv();
        try {
            archivo.guardarEjecuciones(CARPETA_RESULTADOS + "/ejecuciones_java.csv", resultados);
            archivo.guardarHistogramas(CARPETA_RESULTADOS + "/histogramas_java.csv", histogramas);
            consola.mostrarMensaje("Resultados guardados en la carpeta resultados/.");
        } catch (IOException error) {
            consola.mostrarMensaje("No se pudieron guardar los CSV: " + error.getMessage());
        }
    }
}
