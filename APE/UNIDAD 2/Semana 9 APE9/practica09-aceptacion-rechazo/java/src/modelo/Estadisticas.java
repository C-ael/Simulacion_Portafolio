package modelo;

// Media y varianza de una muestra
public class Estadisticas {

    public static double media(double[] datos) {
        if (datos.length == 0) {
            return Double.NaN;
        }
        double suma = 0;
        for (double x : datos) {
            suma += x;
        }
        return suma / datos.length;
    }

    // Varianza poblacional (se divide entre N)
    public static double varianza(double[] datos) {
        if (datos.length == 0) {
            return Double.NaN;
        }
        double m = media(datos);
        double suma = 0;
        for (double x : datos) {
            suma += (x - m) * (x - m);
        }
        return suma / datos.length;
    }
}
