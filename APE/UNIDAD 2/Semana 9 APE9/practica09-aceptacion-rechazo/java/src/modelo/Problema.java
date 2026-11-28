package modelo;

// Problema: una distribución objetivo f(x), una propuesta g(x) y la constante M tal que f(x) <= M·g(x).
// Cada problema sabe generar un candidato con su propuesta y calcular la probabilidad de aceptarlo.
public enum Problema {

    F1("f1", "f(x) = 2x con propuesta uniforme", "f(x) = 2x", "g(x) = 1", 2.0, 2.0 / 3, 1.0 / 18),
    F2("f2", "f(x) = 3x² con propuesta uniforme", "f(x) = 3x²", "g(x) = 1", 3.0, 3.0 / 4, 3.0 / 80),
    // Misma f(x) = 3x² con propuesta g(x) = 2x: el candidato se genera con la Transformada Inversa, X = raíz(U)
    F3("f3", "f(x) = 3x² con propuesta g(x) = 2x", "f(x) = 3x²", "g(x) = 2x", 1.5, 3.0 / 4, 3.0 / 80);

    public final String clave;          // nombre corto para archivos y tablas
    public final String titulo;
    public final String objetivo;       // texto de f(x), para mostrar
    public final String propuesta;      // texto de g(x), para mostrar
    public final double cota;           // M
    public final double mediaTeorica;
    public final double varianzaTeorica;

    Problema(String clave, String titulo, String objetivo, String propuesta, double cota,
             double mediaTeorica, double varianzaTeorica) {
        this.clave = clave;
        this.titulo = titulo;
        this.objetivo = objetivo;
        this.propuesta = propuesta;
        this.cota = cota;
        this.mediaTeorica = mediaTeorica;
        this.varianzaTeorica = varianzaTeorica;
    }

    // Densidad objetivo
    public double f(double x) {
        return this == F1 ? 2 * x : 3 * x * x;
    }

    // Densidad propuesta
    public double g(double x) {
        return this == F3 ? 2 * x : 1.0;
    }

    // Candidato X con densidad g
    public double generar(GeneradorLCG generador) {
        return this == F3 ? Math.sqrt(generador.siguiente()) : generador.siguiente();
    }

    // E = 1/M: de cada M candidatos se acepta en promedio uno
    public double eficienciaTeorica() {
        return 100.0 / cota;
    }

    // R = f(X) / (M·g(X)): la probabilidad de aceptar al candidato X
    public double probabilidadAceptacion(double x) {
        double denominador = cota * g(x);
        if (denominador == 0) {
            return 0.0;                 // donde g vale 0 no se puede aceptar
        }
        return f(x) / denominador;
    }

    // Comprueba que f(x) <= M·g(x) en 1000 puntos de (0, 1]; si no se cumple, M no sirve
    public boolean cotaValida() {
        for (int i = 1; i <= 1000; i++) {
            double x = i / 1000.0;
            if (f(x) > cota * g(x) + 1e-12) {
                return false;
            }
        }
        return true;
    }
}
