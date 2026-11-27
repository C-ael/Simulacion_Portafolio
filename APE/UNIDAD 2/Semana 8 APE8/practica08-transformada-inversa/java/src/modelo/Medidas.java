package modelo;

// Media y varianza experimentales y teóricas, con su error porcentual
public class Medidas {
    public final double mediaExp;
    public final double varExp;
    public final double mediaTeo;
    public final double varTeo;
    public final double errorMedia;
    public final double errorVar;

    public Medidas(double[] datos, double mediaTeorica, double varianzaTeorica) {
        this.mediaExp = Estadisticas.media(datos);
        this.varExp = Estadisticas.varianza(datos);
        this.mediaTeo = mediaTeorica;
        this.varTeo = varianzaTeorica;
        this.errorMedia = Estadisticas.errorPorcentual(mediaExp, mediaTeorica);
        this.errorVar = Estadisticas.errorPorcentual(varExp, varianzaTeorica);
    }
}
