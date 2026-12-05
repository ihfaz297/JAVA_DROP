// IO.java - STAND-IN for Java 25's built-in IO class, so sir's drivers run on JDK 24.
// Not part of the exam. On the lab PCs (JDK 25) IO is built in. Don't copy this file there.
public class IO {
    private static final java.io.BufferedReader IN =
        new java.io.BufferedReader(new java.io.InputStreamReader(System.in)); // ONE shared reader
    public static void println(Object o) { System.out.println(o); }
    public static void println() { System.out.println(); }
    public static void print(Object o) { System.out.print(o); }
    public static String readln() {
        try { return IN.readLine(); } catch (java.io.IOException e) { throw new RuntimeException(e); }
    }
    public static String readln(String prompt) { print(prompt); return readln(); }
}
