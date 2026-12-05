// =====================================================================================
// STEP 1c · Q1 · FROM MEMORY. The real exam feeling.              (target: 8 minutes)
// Write the WHOLE class A below. Run:   python ../../case_tester.py Q1
// Don't look at 1a/1b. If stuck 5+ min: peek at ../../demo2324/_sol/A.java, close it, retype.
// =====================================================================================
//
// THE EXAM METHOD (do it in this order, every question, tomorrow too):
//   1. GATE    : read the top of Q1.java. Write down every public/private it demands.
//   2. CALLS   : read main(). List every  new A(..)  /  a.method(..)  /  A.method(..)
//   3. SKELETON: write the class with EMPTY methods (return 0; / return "";) and RUN the
//                tester. It must compile. Compiling + wrong answers > not compiling.
//   4. FORMULA : fill in each method body using the samples.
//
// What Q1.java needs from you (you work out the rest):
//   [ ] class A, which the gate checks
//   [ ] field i, which the gate checks
//   [ ] constructor that takes one int
//   [ ] m1(int) -> int, called on an object       samples: "5 10" -> 15, "85 95" -> 180
//   [ ] m2(String) -> String, called as A.m2(s)   sample : "bccaaeebac" -> "bccbbeebbc"
// -------------------------------------------------------------------------------------
// Your name, Reg no

// write class A here
public class A{
    private int i;

    public A(int i){
        this.i = i;
    }

    public int m1(int a){return i + a + 1;}
    public static String m2(String s){ return s.replace('a','b'); }
}