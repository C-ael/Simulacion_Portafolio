package modelo;

// Resultado de una simulación de aceptación-rechazo
public class Resultado {

    public final Problema problema;
    public final int n;                     // candidatos generados (NG)
    public final double[] aceptados;        // valores X aceptados
    public final double mediaExp;
    public final double varExp;

    public Resultado(Problema problema, int n, double[] aceptados) {
        this.problema = problema;
        this.n = n;
        this.aceptados = aceptados;
        this.mediaExp = Estadisticas.media(aceptados);
        this.varExp = Estadisticas.varianza(aceptados);
    }

    public int cantidadAceptados() {
        return aceptados.length;
    }

    public int cantidadRechazados() {
        return n - aceptados.length;
    }

    // E = (NA / NG) * 100
    public double eficiencia() {
        return (double) aceptados.length / n * 100;
    }
}
