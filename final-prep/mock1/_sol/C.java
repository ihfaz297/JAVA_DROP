// Name: ___  Reg: ___
class F extends E {
    F(int code) { super("unlucky", code); }
}

class C {
    static int calls;

    static int safeDiv(int a, int b) { return a / b; }   // b==0 -> ArithmeticException("/ by zero") for free

    static int check(int v) throws E {                     // checked -> must declare
        if (v < 0) throw new E("negative", v);
        if (v == 13) throw new F(13);
        if (v > 100) throw new E("too big", v);
        return v;
    }

    static void wrap(int v) {                              // no throws: RuntimeException is unchecked
        try { check(v); }
        catch (E e) { throw new RuntimeException("wrapped", e); } // chain cause
    }

    static int tricky(int v) {
        try {
            if (v % 2 != 0) throw new IllegalStateException();
            return v * 2;
        } catch (IllegalStateException e) {
            return -1;
        } finally {
            calls++;                                       // runs even after return
        }
    }
}
