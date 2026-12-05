// Name: ___  Reg: ___
public class A {                                   // reflection check: class must be PUBLIC
    private int i;                                 // reflection check: field i must be PRIVATE

    public A(int i) { this.i = i; }

    public int m1(int k) { return i + k; }         // 5 10 -> 15, 85 95 -> 180

    public static String m2(String s) {            // called as A.m2(s) -> STATIC
        return s.replace('a', 'b');                // bccaaeebac -> bccbbeebbc
    }
}
