// =====================================================================================
// STEP 2a · Q2 · INHERITANCE + INTERFACE + INNER CLASS               (about 20 minutes)
// Fill every ___ , save, run:   python ../../case_tester.py Q2
// =====================================================================================
//
// Open D.java and I.java first (they're provided, so you can't change them):
//     public class D { private int x;  D(int x) {...}  public int m1() { return x; } }
//     public interface I { String m2(String s); }
//
// LESSON 1: extends vs implements
//   class B extends D        -> B IS-A D. B gets D's public methods. ONE parent only.
//   class B implements I     -> B PROMISES to write every method listed in I.
//   Both together:  class B extends D implements I   (extends ALWAYS comes first)
//   Nobody TELLS you to extend D. You work it out: D is provided, has m1(), and the
//   samples need n[0] (which goes to D) inside m1. So B must be a D.
//
// LESSON 2: super(...): building the parent part first
//   B's constructor gets x and y. x belongs to D (D's field), so hand it to D's
//   constructor with  super(x);  This MUST be the first line of B's constructor.
//
// LESSON 3: private means private, even for your child class
//   x is PRIVATE in D. Inside B, writing  x  gives a compile error: "x has private access in D".
//   But D has a PUBLIC method m1() that returns x. So ask the parent:  super.m1()
//   "super.m1()" = run the PARENT's version of m1 (not mine), which gives you x.
//
// LESSON 4: @Override + getDeclaredMethod
//   The gate does B.class.getDeclaredMethod("m1"). "Declared" = written INSIDE B.
//   Inheriting m1 from D is NOT enough. You get a crash: NoSuchMethodException: B.m1()
//   @Override above a method = "I'm replacing a parent/interface method". If you
//   mistype the name, the compiler catches it. Always use it.
//
// LESSON 5: inner class
//   Q2.java does:   B.N bn = b.new N(n[2]);
//   "b.new N" = an N that belongs to the object b. That's an INNER class (no static).
//   An inner class can call the outer object's methods directly, e.g. m1().
//   (A static nested class would be created as  new B.N(..)  instead. Different thing.)
//
// SAMPLES: "5 10 15" + "bbcaaaaaacd"  ->  15 / BBCAAAAAACD / 30
//          m1 = x + y = 5 + 10 = 15;   m2 = upper case;   m3 = z + m1() = 15 + 15 = 30
// -------------------------------------------------------------------------------------
// Your name, Reg no

public class B extends D implements I {      // LESSON 1
    private int y;                                // gate: "Field y must be private"

    public B(int x, int y) {
        super(x);                                   // LESSON 2: give x to D's constructor
        this.y = y;
    }

    @Override
    public int m1() {
        return super.m1() + y;                           // LESSON 3: get x from the parent
    }

    @Override
    public String m2(String s) {                  // this is I's method, so it MUST be public
        return s.toUpperCase();                           // "bbca" -> "BBCA"
    }

    public class N {                              // LESSON 5 (gate: "Class N must be public")
        private int z;                            // gate: "Field z must be private"

        public N(int z) {
            this.z = z;
        }

        public int m3() {
            return z + m1();                       // LESSON 5: call the OUTER object's m1
        }
    }
}
