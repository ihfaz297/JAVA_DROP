// Name: ___  Reg: ___
public class B extends D implements I {            // D: x is PRIVATE -> reach it only via super.m1()
    private int y;

    public B(int x, int y) { super(x); this.y = y; }

    @Override
    public int m1() { return super.m1() + y; }     // must be DECLARED in B (getDeclaredMethod), 5 10 -> 15

    @Override
    public String m2(String s) { return s.toUpperCase(); }   // from I

    public class N {                               // INNER (b.new N(..)), must be public
        private int z;
        public N(int z) { this.z = z; }
        public int m3() { return z + m1(); }       // 15 + 15 = 30 ; calls OUTER m1()
    }
}
