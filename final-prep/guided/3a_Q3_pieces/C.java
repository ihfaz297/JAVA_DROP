// =====================================================================================
// STEP 3a · Q3 · EXCEPTION + PREDICATE + ENUM + GENERICS             (about 25 minutes)
// Fill every ___ , save, run:   python ../../case_tester.py Q3
// Q3 looks scary because it mixes 4 topics, but each one is ONE line. Go lesson by lesson.
// =====================================================================================
//
// LESSON 1: your object IS the exception
//   Q3.java does:   C c = new C(n[0]);   try { throw c; } catch (C ex) { IO.println(ex); }
//   You can only "throw" something that's an exception. So C must  extends Exception
//   (RuntimeException also works here). Exception is built into Java, so no import is needed.
//
// LESSON 2: what println(ex) prints = ex.toString()
//   Default toString of an exception = "ClassName: message", e.g. "C: 2". That's WRONG here.
//   The samples want  "Exception: C: 2"  where 2 = n[0] (stored in w).
//   So write your own toString(). It MUST be:  public String toString()
//   (public because Object's toString is public, and you can't make it less visible.)
//
// LESSON 3: Predicate: a method that returns a yes/no test
//   Q3.java does:   c.m1().test(n[1]) ? "Even" : "Odd"
//   m1() returns an OBJECT that has a  .test(...)  method -> that's a  Predicate<Integer>.
//   You create one with a LAMBDA:   v -> (some true/false expression about v)
//   e.g.  v -> v > 10   means "test(v) is true when v > 10".
//   Sample: n[1]=3 -> "Odd", n[1]=8 -> "Even". So test must be true when v is EVEN.
//   Even = remainder 0 when divided by 2  ->  the % operator.
//
// LESSON 4: enum: a fixed list of named constants
//   E.java:  public enum E { AA, BB, CC, DD, EE, FF, GG, HH, II, JJ; }
//   E.values()     -> an array of all of them, in order: [AA, BB, CC, ...]
//   E.values()[0]  -> AA  (counting starts at 0, like any array)
//   Sample: k = 4 -> EE (AA=0, BB=1, CC=2, DD=3, EE=4). m2 is called as C.m2(...) -> static.
//
// LESSON 5: a generic method (the gate says "m3 must be generic")
//   Q3.java calls m3 with an Integer[] AND with a Double[]. One method for both:
//       public <T extends Number> double m3(T[] a)
//   <T extends Number> = "T can be any number type (Integer, Double, Long...)".
//   It goes BEFORE the return type. Every Number has  .doubleValue()  to turn it into a double.
//   Sample: {2,3,4} -> 9.0   (a double prints with .0, so m3 must return double)
// -------------------------------------------------------------------------------------
// Your name, Reg no

import java.util.function.Predicate;                 // Predicate lives here, so the import is needed

public class C extends Throwable {                         // LESSON 1
    private int w;                                   // gate: "Field w must be private"

    public C(int w) {
        this.w = w;
    }

    @Override
    public String toString() {                            // LESSON 2: which method does println call?
        return "Exception: C: " + w;               // LESSON 2: the number to show
    }

    public Predicate<Integer> m1() {
        return v -> v % 2 == 0;                             // LESSON 3: true when v is even
    }

    public static E m2(int k) {
        return E.values()[k];                           // LESSON 4
    }

    public <T extends Number> double m3(T[] a) {        // LESSON 5
        double s = 0;
        for (T t : a) {                              // for-each: t = each element of a
            s += t.doubleValue();                            // LESSON 5: Number -> double
        }
        return s;
    }
}
