package vista;

import modelo.Histograma;
import modelo.Medidas;

import java.util.Locale;

// Todo lo que se imprime en la terminal
public class Consola {

    private String f(String formato, Object... valores) {
        return String.format(Locale.US, formato, valores);      // Locale.US: el decimal es punto
    }

    private String lista(double[] valores, int cantidad) {
        StringBuilder texto = new StringBuilder();
        for (int i = 0; i < Math.min(cantidad, valores.length); i++) {
            texto.append(f("%.4f", valores[i])).append("  ");
        }
        return texto.toString().trim();
    }

    public void mostrarInicio(int n, long semilla, Double tasa, double[] tasas) {
        System.out.println("=== Generación de variables aleatorias con la Transformada Inversa (Java) ===");
        System.out.println("Uniforme U(0,1) y exponencial con  x = -ln(1 - u) / lambda");
        System.out.println("N = " + n + "   Semilla = " + semilla + "   Lambda principal = " + tasa
                + "   Tasas a comparar = " + java.util.Arrays.toString(tasas));
        System.out.println();
    }

    // Algoritmo 1: variables uniformes
    public void mostrarUniformes(double[] uniformes, Medidas medidas, Histograma histograma) {
        int n = uniformes.length;
        int intervalos = histograma.frecuencias.length;
        System.out.println("--- 1. Variables uniformes U(0,1) ---");
        System.out.println("Cantidad generada: " + n);
        System.out.println("Primeros 10 valores: " + lista(uniformes, 10));
        System.out.println(f("Media experimental    = %.6f   (teórica %.6f, error %.4f %%)",
                medidas.mediaExp, medidas.mediaTeo, medidas.errorMedia));
        System.out.println(f("Varianza experimental = %.6f   (teórica %.6f, error %.4f %%)",
                medidas.varExp, medidas.varTeo, medidas.errorVar));
        System.out.println("Histograma de U (" + intervalos + " intervalos de igual ancho):");
        System.out.println(f("%16s%12s%11s", "Intervalo", "Observada", "Esperada"));
        for (int i = 0; i < intervalos; i++) {
            String cierre = (i == intervalos - 1) ? "]" : ")";
            String intervalo = f("[%.2f, %.2f", histograma.limites[i], histograma.limites[i + 1]) + cierre;
            System.out.println(f("%16s%12d%11.1f", intervalo, histograma.frecuencias[i], (double) n / intervalos));
        }
        System.out.println();
    }

    // Algoritmo 2: transformada inversa
    public void mostrarTransformada(double[] uniformes, double[] exponenciales, double tasa) {
        System.out.println("--- 2. Transformada Inversa, lambda = " + tasa + " ---");
        System.out.println("Cantidad de datos generados: " + exponenciales.length);
        System.out.println("Primeros 10 valores:");
        System.out.println(f("%10s%24s", "u", "x = -ln(1-u)/lambda"));
        for (int i = 0; i < Math.min(10, exponenciales.length); i++) {
            System.out.println(f("%10.6f%24.6f", uniformes[i], exponenciales[i]));
        }
        System.out.println();
    }

    // Algoritmo 4: medidas experimentales contra teóricas
    public void mostrarMedidas(double tasa, Medidas medidas, double menorQueMedia) {
        System.out.println("--- 3 y 4. Histograma y medidas estadísticas, lambda = " + tasa + " ---");
        System.out.println(f("%-12s%14s%12s%10s", "", "Experimental", "Teórica", "Error %"));
        System.out.println(f("%-12s%14.6f%12.6f%10.4f", "Media", medidas.mediaExp, medidas.mediaTeo, medidas.errorMedia));
        System.out.println(f("%-12s%14.6f%12.6f%10.4f", "Varianza", medidas.varExp, medidas.varTeo, medidas.errorVar));
        System.out.println(f("Valores menores que la media (1/lambda): %.2f %%  (teórico %.2f %%)",
                menorQueMedia * 100, (1 - Math.exp(-1)) * 100));
        System.out.println();
    }

    // Algoritmo 5: tabla de la ficha con distintos lambda (la clave es "exponencial,lambda")
    public void mostrarTablaLambda(double[] tasas, Medidas[] medidas) {
        System.out.println("--- 5. Experimentación con diferentes valores de lambda ---");
        System.out.println(f("%7s%15s%13s%9s%14s%12s%9s", "Lambda", "Media teórica", "Media exp.", "Error %",
                "Var. teórica", "Var. exp.", "Error %"));
        for (int i = 0; i < tasas.length; i++) {
            Medidas m = medidas[i];
            System.out.println(f("%7s%15.4f%13.4f%9.3f%14.4f%12.4f%9.3f", String.valueOf(tasas[i]),
                    m.mediaTeo, m.mediaExp, m.errorMedia, m.varTeo, m.varExp, m.errorVar));
        }
        System.out.println();
    }

    public void mostrarMensaje(String texto) {
        System.out.println(texto);
    }
}
