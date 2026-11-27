package modelo;

// Medidas estadísticas de una muestra
public class Estadisticas {

    public static double media(double[] datos) {
        double suma = 0;
        for (double x : datos) {
            suma += x;
        }
        return suma / datos.length;
    }

    // Varianza poblacional: promedio de los cuadrados de las diferencias con la media
    public static double varianza(double[] datos) {
        double m = media(datos);
        double suma = 0;
        for (double x : datos) {
            suma += (x - m) * (x - m);
        }
        return suma / datos.length;
    }

    public static double errorPorcentual(double experimental, double teorico) {
        return Math.abs(experimental - teorico) / teorico * 100;
    }

    // Qué parte de los datos es menor que "limite" (entre 0 y 1)
    public static double proporcionMenor(double[] datos, double limite) {
        int cuenta = 0;
        for (double x : datos) {
            if (x < limite) {
                cuenta++;
            }
        }
        return (double) cuenta / datos.length;
    }

    public static double maximo(double[] datos) {
        double mayor = datos[0];
        for (double x : datos) {
            mayor = Math.max(mayor, x);
        }
        return mayor;
    }
}
