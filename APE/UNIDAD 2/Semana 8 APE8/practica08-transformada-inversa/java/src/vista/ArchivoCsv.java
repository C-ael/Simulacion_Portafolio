package vista;

import modelo.Histograma;
import modelo.Medidas;

import java.io.File;
import java.io.IOException;
import java.io.PrintWriter;
import java.util.Locale;
import java.util.Map;

// Guarda los resultados en CSV (mismo formato que Python).
// Las claves de los mapas son "distribucion,lambda", por ejemplo "exponencial,0.5".
// Locale.US para que el decimal sea punto y no coma.
public class ArchivoCsv {

    private PrintWriter abrir(String ruta) throws IOException {
        File archivo = new File(ruta);
        if (archivo.getParentFile() != null) {
            archivo.getParentFile().mkdirs();   // crea la carpeta si no existe
        }
        return new PrintWriter(archivo, "UTF-8");
    }

    public void guardarMedidas(String ruta, Map<String, Medidas> medidas, int n) throws IOException {
        try (PrintWriter escritor = abrir(ruta)) {
            escritor.println("distribucion,lambda,n,media,varianza");
            for (Map.Entry<String, Medidas> fila : medidas.entrySet()) {
                Medidas m = fila.getValue();
                escritor.println(String.format(Locale.US, "%s,%d,%.12f,%.12f", fila.getKey(), n, m.mediaExp, m.varExp));
            }
        }
    }

    public void guardarPrimeros(String ruta, double[] uniformes, double[] exponenciales) throws IOException {
        try (PrintWriter escritor = abrir(ruta)) {
            escritor.println("i,u,x");
            for (int i = 0; i < Math.min(10, uniformes.length); i++) {
                escritor.println(String.format(Locale.US, "%d,%.12f,%.12f", i + 1, uniformes[i], exponenciales[i]));
            }
        }
    }

    public void guardarHistogramas(String ruta, Map<String, Histograma> histogramas) throws IOException {
        try (PrintWriter escritor = abrir(ruta)) {
            escritor.println("distribucion,lambda,intervalo,limite_inferior,limite_superior,frecuencia");
            for (Map.Entry<String, Histograma> fila : histogramas.entrySet()) {
                Histograma h = fila.getValue();
                for (int i = 0; i < h.frecuencias.length; i++) {
                    escritor.println(String.format(Locale.US, "%s,%d,%.12f,%.12f,%d", fila.getKey(), i + 1,
                            h.limites[i], h.limites[i + 1], h.frecuencias[i]));
                }
            }
        }
    }
}
