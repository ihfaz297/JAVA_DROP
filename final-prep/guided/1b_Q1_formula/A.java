// =====================================================================================
// STEP 1b · Q1 · FINDING THE FORMULA + static vs instance            (about 15 minutes)
// Fill every ___ , save, run:   python ../../case_tester.py Q1
// =====================================================================================
//
// LESSON 1: read main() to see WHAT is called and HOW
//   Q1.java does:
//       A a = new A(n[0]);      -> a constructor that takes one int
//       int x = a.m1(n[1]);     -> called on an OBJECT (a.)  -> normal (instance) method
//       String y = A.m2(s);     -> called on the CLASS (A.)  -> must be STATIC
//   Rule: ClassName.method()  means static.   object.method()  means instance.
//   If you forget static here, Q1.java won't even compile ("non-static method ... cannot
//   be referenced from a static context"), and that's 0 for the question.
//
// LESSON 2: work out the formula from the samples (Question.pdf, Q1)
//   input "5 10"  -> 15        input "15 20" -> 35        input "85 95" -> 180
//   n[0] goes into the constructor (stored in i), n[1] is passed to m1 as k.
//   5 & 10 -> 15 ... 85 & 95 -> 180. What's the simplest thing that fits ALL of them?
//   (Always try + first, then *, then combinations. Check 2-3 samples, not just one.)
//
// LESSON 3: strings, compare character by character
//   "bccaaeebac"  ->  "bccbbeebbc"
//    b c c a a e e b a c
//    b c c b b e e b b c      <- every 'a' became 'b'. Nothing else changed.
//   s.replace('x', 'y') replaces EVERY x with y and returns a NEW string.
//   (Strings never change in place: s.replace(...) alone does nothing, you must RETURN it.)
//   Single quotes 'a' = one char.  Double quotes "a" = a String. replace accepts both pairs.
// -------------------------------------------------------------------------------------
// IHFAZ AHMED ADIB, 2022331008

public class A {
    private int i;

    public A(int i) {
        this.i = i;                // store the parameter in the FIELD (hint: two words joined by a dot)
    }

    public int m1(int k) {
        return i + k;             // the formula from LESSON 2
    }

    public static String m2(String s) {     // LESSON 1: called as A.m2(s)
        return s.replace('a', 'b');      // LESSON 3: which char becomes which?
    }
}
