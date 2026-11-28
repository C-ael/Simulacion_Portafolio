package vista;

import modelo.Problema;
import modelo.Resultado;

import java.util.List;
import java.util.Locale;

// Todo lo que se imprime en la terminal
public class Consola {

    public void mostrarInicio(List<Integer> tamanos, long semilla, List<Problema> problemas, int intervalos) {
        System.out.println("=== Método de aceptación-rechazo de Von Neumann (Java) ===");
        System.out.println("Se genera un candidato X con la propuesta g(x) y un U uniforme; se acepta X si U <= f(X) / (M·g(X)).");
        System.out.println("Candidatos por simulación = " + tamanos + "   Semilla = " + semilla
                + "   Intervalos del histograma = " + intervalos);
        StringBuilder claves = new StringBuilder();
        for (Problema p : problemas) {
            claves.append(claves.length() == 0 ? "" : ", ").append(p.clave);
        }
        System.out.println("Problemas: " + claves);
        System.out.println();
    }

    public void mostrarProblema(Problema problema) {
        System.out.println("--- " + problema.titulo + " ---");
        System.out.println(String.format(Locale.US, "Objetivo: %s    Propuesta: %s    M = %s    Eficiencia teórica = 1/M = %.2f %%",
                problema.objetivo, problema.propuesta, formatoCota(problema.cota), problema.eficienciaTeorica()));
        System.out.println(String.format("%11s%11s%12s%14s%11s%12s%12s%12s", "Candidatos", "Aceptados", "Rechazados",
                "Eficiencia %", "Teórica %", "Diferencia", "Media exp.", "Var. exp."));
    }

    public void mostrarFila(Resultado r) {
        System.out.println(String.format(Locale.US, "%11d%11d%12d%14.2f%11.2f%+12.2f%12s%12s", r.n,
                r.cantidadAceptados(), r.cantidadRechazados(), r.eficiencia(), r.problema.eficienciaTeorica(),
                r.eficiencia() - r.problema.eficienciaTeorica(), decimal(r.mediaExp, 4), decimal(r.varExp, 5)));
    }

    public void mostrarFinProblema() {
        System.out.println();
    }

    public void mostrarMensaje(String texto) {
        System.out.println(texto);
    }

    private String decimal(double valor, int cifras) {
        return Double.isNaN(valor) ? "n/a" : String.format(Locale.US, "%." + cifras + "f", valor);
    }

    private String formatoCota(double cota) {
        return cota == Math.floor(cota) ? String.valueOf((int) cota) : String.valueOf(cota);
    }
}
