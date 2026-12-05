// Name: ___  Reg: ___
import java.util.function.Predicate;

public class C extends Exception {                 // `throw c` + `catch (C ex)` -> C is a Throwable
    private int w;

    public C(int w) { this.w = w; }

    @Override
    public String toString() { return "Exception: C: " + w; }   // IO.println(ex) calls toString()

    public Predicate<Integer> m1() { return v -> v % 2 == 0; }  // .test(n) -> true = "Even"

    public static E m2(int k) { return E.values()[k]; }          // 4 -> EE (AA is index 0)

    public <T extends Number> double m3(T[] a) {                 // generic; erases to m3(Number[])
        double sum = 0;
        for (T t : a) sum += t.doubleValue();
        return sum;
    }
}
