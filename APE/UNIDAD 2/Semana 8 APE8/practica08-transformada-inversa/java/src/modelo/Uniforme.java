package modelo;

// Distribución uniforme U(0,1): generar la muestra y sus valores teóricos
public class Uniforme {

    // Algoritmo 1: n números pseudoaleatorios entre 0 y 1
    public static double[] generarUniformes(GeneradorLCG generador, int n) {
        double[] u = new double[n];
        for (int i = 0; i < n; i++) {
            u[i] = generador.siguiente();
        }
        return u;
    }

    public static double mediaTeorica() {
        return 0.5;
    }

    public static double varianzaTeorica() {
        return 1.0 / 12;
    }
}
