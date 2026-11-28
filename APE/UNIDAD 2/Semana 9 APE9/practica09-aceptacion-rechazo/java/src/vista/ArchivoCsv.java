package vista;

import modelo.Histograma;
import modelo.Resultado;

import java.io.File;
import java.io.IOException;
import java.io.PrintWriter;
import java.util.Locale;
import java.util.Map;

// Guarda los resultados en CSV (mismo formato que Python).
// Locale.US para que el decimal sea punto y no coma.
public class ArchivoCsv {

    private PrintWriter abrir(String ruta) throws IOException {
        File archivo = new File(ruta);
        if (archivo.getParentFile() != null) {
            archivo.getParentFile().mkdirs();   // crea la carpeta si no existe
        }
        return new PrintWriter(archivo, "UTF-8");
    }

    // Las claves de los mapas son "problema,n", por ejemplo "f1,1000"
    public void guardarEjecuciones(String ruta, Map<String, Resultado> resultados) throws IOException {
        try (PrintWriter escritor = abrir(ruta)) {
            escritor.println("problema,n,aceptados,rechazados,media,varianza");
            for (Map.Entry<String, Resultado> fila : resultados.entrySet()) {
                Resultado r = fila.getValue();
                escritor.println(String.format(Locale.US, "%s,%d,%d,%.12f,%.12f", fila.getKey(),
                        r.cantidadAceptados(), r.cantidadRechazados(), r.mediaExp, r.varExp));
            }
        }
    }

    public void guardarHistogramas(String ruta, Map<String, Histograma> histogramas) throws IOException {
        try (PrintWriter escritor = abrir(ruta)) {
            escritor.println("problema,n,intervalo,limite_inferior,limite_superior,frecuencia");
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
