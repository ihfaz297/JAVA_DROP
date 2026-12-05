// =====================================================================================
// STEP 3b · Q3 · YOU WRITE THE BODIES                                (about 15 minutes)
// Each ___ is a whole statement (some need 2-3). Fill, save, run:  python ../../case_tester.py Q3
// =====================================================================================
//
// QUICK RECAP (from 3a):
//   println(ex) prints toString()         -> return "Exception: C: " + w;
//   Predicate lambda                      -> return v -> v % 2 == 0;
//   enum by number                        -> return E.values()[k];
//   sum any Number[]                      -> double s = 0; for (T t : a) s += t.doubleValue(); return s;
// Try to fill these WITHOUT scrolling up to the recap. Cover it with your hand if you need to.
//
// SAMPLES: "2 8 14 20 26 29" -> Exception: C: 2 / Even / EE / 24.0 / 75.0
// -------------------------------------------------------------------------------------
// Your name, Reg no

import java.util.function.Predicate;

public class C extends Exception {
    private int w;

    public C(int w) {
        this.w = w;
    }

    @Override
    public String toString() {
        return "Exception: C: " + w;
    }

    public Predicate<Integer> m1() {
        return v -> v % 2 == 0;
    }

    public static E m2(int k) {
        return E.values()[k];
    }

    public <T extends Number> double m3(T[] a) {
        double sum = 0;
        for(T x: a){
            sum += x.doubleValue();
        }
        return sum;
    }
}
