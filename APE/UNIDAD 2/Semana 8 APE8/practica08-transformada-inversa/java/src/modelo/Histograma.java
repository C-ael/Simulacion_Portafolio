package modelo;

// Histograma: cuenta cuántos datos caen en cada intervalo (todos de igual ancho)
public class Histograma {

    public final double[] limites;      // bordes de los intervalos (intervalos + 1 valores)
    public final int[] frecuencias;     // cuántos datos hay en cada intervalo

    public Histograma(double[] datos, int intervalos, double minimo, double maximo) {
        if (maximo <= minimo) {
            maximo = minimo + 1;        // evita ancho cero si todos los datos son iguales
        }
        double ancho = (maximo - minimo) / intervalos;
        frecuencias = new int[intervalos];
        for (double x : datos) {
            if (x >= minimo && x <= maximo) {
                int i = Math.min((int) ((x - minimo) / ancho), intervalos - 1);   // el máximo cae en el último
                frecuencias[i]++;
            }
        }
        limites = new double[intervalos + 1];
        for (int i = 0; i <= intervalos; i++) {
            limites[i] = minimo + i * ancho;
        }
    }
}
