// I.java  (PROVIDED - DO NOT MODIFY)
interface I {
    int BASE = 100;
    int calc(int a, int b);
    default String show(int a, int b) { return a + "#" + b + "=" + calc(a, b); }
    static int twice(int v) { return 2 * v; }
    interface Shape { double area(); String name(); }
}
