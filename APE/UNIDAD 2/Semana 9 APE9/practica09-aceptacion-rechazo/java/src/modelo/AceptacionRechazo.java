package modelo;

// Algoritmo de aceptación-rechazo de Von Neumann (pasos 5.1 a 5.6 de la guía)
public class AceptacionRechazo {

    public Resultado simular(Problema problema, int n, GeneradorLCG generador) {
        double[] aceptados = new double[n];
        int cantidad = 0;
        for (int i = 0; i < n; i++) {
            double x = problema.generar(generador);                 // 5.1 candidato X con la propuesta g
            double u = generador.siguiente();                       // 5.2 U uniforme entre 0 y 1
            double r = problema.probabilidadAceptacion(x);          // 5.3 a 5.5 R = f(X) / (M·g(X))
            if (u <= r) {                                           // 5.6 criterio de aceptación
                aceptados[cantidad++] = x;
            }
        }
        return new Resultado(problema, n, java.util.Arrays.copyOf(aceptados, cantidad));
    }
}
