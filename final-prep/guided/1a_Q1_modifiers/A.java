// =====================================================================================
// STEP 1a · Q1 · THE MODIFIER GATE                                  (about 10 minutes)
// HOW: replace every ___ with a word. Save (Ctrl+S). In the terminal (this folder):
//          python ../../case_tester.py Q1
//      Repeat until it says 10/10 passed.
// =====================================================================================
//
// LESSON 1: why modifiers decide your marks
//   Open Q1.java. The first ~20 lines are NOT the exam question. They're a GATE.
//   Before printing anything, sir's code checks your class with "reflection":
//       Modifier.isPublic(A.class.getModifiers())                -> "class A must be public"
//       Modifier.isPrivate(A.class.getDeclaredField("i")...)     -> "field i must be private"
//       Modifier.isPublic(A.class.getDeclaredMethod("m1", ...))  -> "method m1 must be public"
//   If ONE check fails, main() prints an error and stops, so ALL 10 tests fail.
//   That means: perfect logic + one wrong modifier = 0 marks for the question.
//
// LESSON 2: the 3 words
//   public  = anyone can use it         -> classes, methods, constructors
//   private = only THIS class can use it -> fields (variables inside the class)
//   (nothing) = "package-private". Sir's gate REJECTS it. Never leave a modifier out.
//
// HABIT FOR TOMORROW: public class, private fields, public methods. Every single time.
// -------------------------------------------------------------------------------------
// IHFAZ AHMED ADIB, 2022331008            <- in the exam, this comment line is REQUIRED at the top

public class A {                   // the gate: "Class A must be public"

    private int i;                  // the gate: "Field i must be private"

    public A(int i) {           // constructor: same name as the class, no return type
        this.i = i;             // this.i = the FIELD, i = the parameter
    }

    public int m1(int k) {         // the gate: "Method m1 must be public"
        return i + k;
    }

    public static String m2(String s) {   // the gate: "Method m2 must be public"
        return s.replace('a', 'b');
    }
}
