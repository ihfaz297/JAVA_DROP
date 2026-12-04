// Name: ___  Reg: ___
class C implements AutoCloseable {
    static StringBuilder log = new StringBuilder();
    String name;
    C(String name) { this.name = name; log.append("open " + name + ";"); }

    void work(int n) {
        if (n < 0) throw new E("neg");
        log.append("work " + (10 / n) + ";");   // n==0 -> ArithmeticException "/ by zero"
    }
    public void close() { log.append("close " + name + ";"); } // closed in REVERSE order, BEFORE catch

    static void chain(int n) {
        if (n % 2 == 0) {
            IllegalStateException e = new IllegalStateException("even");
            e.initCause(new E("root"));
            throw e;
        }
        throw new E("odd");
    }
    static int parse(String s) {
        try { return Integer.parseInt(s); }
        catch (NumberFormatException e) { return -1; }   // parseInt(null) is ALSO NumberFormatException
    }
}
