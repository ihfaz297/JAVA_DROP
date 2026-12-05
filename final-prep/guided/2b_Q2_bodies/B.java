// =====================================================================================
// STEP 2b · Q2 · YOU WRITE THE BODIES                                (about 15 minutes)
// Each ___ is now a WHOLE statement (or two). Fill, save, run:  python ../../case_tester.py Q2
// =====================================================================================
//
// QUICK RECAP (from 2a):
//   super(x);          -> first line of the constructor, sends x up to D
//   super.m1()         -> the PARENT's m1 = D's private x (you can't touch x directly)
//   return z + m1();   -> an inner class can call the outer object's methods
//   s.toUpperCase()    -> returns a NEW upper-case string
//
// REMINDER: every method body that returns something needs  return ...;
// SAMPLES: "10 15 45" + "bdaaaaceee"  ->  25 / BDAAAACEEE / 70
// -------------------------------------------------------------------------------------
// Your name, Reg no

public class B extends D implements I {
    private int y;

    public B(int x, int y) {
        super(x);
        this.y = y;
    }

    @Override
    public int m1() {
        return y + super.m1();
    }

    @Override
    public String m2(String s) {
        return s.toUpperCase();
    }

    public class N {
        private int z;

        public N(int z) {
            this.z = z;
        }

        public int m3() {
            return z + m1();
        }
    }
}
