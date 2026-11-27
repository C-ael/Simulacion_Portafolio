package modelo;

// Distribución exponencial con la Transformada Inversa
// F(x) = 1 - e^(-lambda x)   →   x = F^-1(u) = -ln(1 - u) / lambda
public class Exponencial {

    // lambda tiene que ser un número real mayor que cero
    public static boolean esTasaValida(double tasa) {
        return Double.isFinite(tasa) && tasa > 0;
    }

    public static double transformadaInversa(double u, double tasa) {
        return -Math.log(1 - u) / tasa;
    }

    // Algoritmo 2: transforma cada u en un valor exponencial
    public static double[] generarExponenciales(double[] uniformes, double tasa) {
        double[] x = new double[uniformes.length];
        for (int i = 0; i < uniformes.length; i++) {
            x[i] = transformadaInversa(uniformes[i], tasa);
        }
        return x;
    }

    public static double mediaTeorica(double tasa) {
        return 1 / tasa;
    }

    public static double varianzaTeorica(double tasa) {
        return 1 / (tasa * tasa);
    }
}
