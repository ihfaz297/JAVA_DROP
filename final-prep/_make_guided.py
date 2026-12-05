"""Maintainer script: builds final-prep/guided/ from demo2324, then VERIFIES every exercise.
   python -I _make_guided.py          (rebuild + verify)"""
import os, re, sys, shutil, subprocess, tempfile, glob

HERE = os.path.dirname(os.path.abspath(__file__))
DEMO = os.path.join(HERE, "demo2324")
OUT = os.path.join(HERE, "guided")
TESTER = os.path.join(HERE, "case_tester.py")
NEEDS = {"Q1": ["Q1.java", "IO.java"], "Q2": ["Q2.java", "D.java", "I.java", "IO.java"], "Q3": ["Q3.java", "E.java", "IO.java"]}

EX = []  # (folder, Q, filename, template, answers-in-order or None for from-memory)
def ex(folder, q, fname, template, answers=None): EX.append((folder, q, fname, template.lstrip("\n"), answers))

# =====================================================================================  Q1
ex("1a_Q1_modifiers", "Q1", "A.java", r'''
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
// Your name, Reg no            <- in the exam, this comment line is REQUIRED at the top

___ class A {                   // the gate: "Class A must be public"

    ___ int i;                  // the gate: "Field i must be private"

    public A(int i) {           // constructor: same name as the class, no return type
        this.i = i;             // this.i = the FIELD, i = the parameter
    }

    ___ int m1(int k) {         // the gate: "Method m1 must be public"
        return i + k;
    }

    ___ static String m2(String s) {   // the gate: "Method m2 must be public"
        return s.replace('a', 'b');
    }
}
''', ["public", "private", "public", "public"])

ex("1b_Q1_formula", "Q1", "A.java", r'''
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
// Your name, Reg no

public class A {
    private int i;

    public A(int i) {
        ___ = i;                // store the parameter in the FIELD (hint: two words joined by a dot)
    }

    public int m1(int k) {
        return ___;             // the formula from LESSON 2
    }

    public ___ String m2(String s) {     // LESSON 1: called as A.m2(s)
        return s.replace(___, ___);      // LESSON 3: which char becomes which?
    }
}
''', ["this.i", "i + k", "static", "'a'", "'b'"])

ex("1c_Q1_from_memory", "Q1", "A.java", r'''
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
''')

# =====================================================================================  Q2
ex("2a_Q2_structure", "Q2", "B.java", r'''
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

public class B extends ___ implements ___ {      // LESSON 1
    private int y;                                // gate: "Field y must be private"

    public B(int x, int y) {
        ___(x);                                   // LESSON 2: give x to D's constructor
        this.y = y;
    }

    @Override
    public int m1() {
        return ___ + y;                           // LESSON 3: get x from the parent
    }

    @Override
    public String m2(String s) {                  // this is I's method, so it MUST be public
        return s.___();                           // "bbca" -> "BBCA"
    }

    public class N {                              // LESSON 5 (gate: "Class N must be public")
        private int z;                            // gate: "Field z must be private"

        public N(int z) {
            this.z = z;
        }

        public int m3() {
            return z + ___;                       // LESSON 5: call the OUTER object's m1
        }
    }
}
''', ["D", "I", "super", "super.m1()", "toUpperCase", "m1()"])

ex("2b_Q2_bodies", "Q2", "B.java", r'''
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
        ___
    }

    @Override
    public int m1() {
        ___
    }

    @Override
    public String m2(String s) {
        ___
    }

    public class N {
        private int z;

        public N(int z) {
            ___
        }

        public int m3() {
            ___
        }
    }
}
''', ["super(x); this.y = y;", "return super.m1() + y;", "return s.toUpperCase();", "this.z = z;", "return z + m1();"])

ex("2c_Q2_from_memory", "Q2", "B.java", r'''
// =====================================================================================
// STEP 2c · Q2 · FROM MEMORY                                       (target: 12 minutes)
// Write the WHOLE class B. Run:  python ../../case_tester.py Q2
// Stuck 5+ min: peek at ../../demo2324/_sol/B.java, close it, retype.
// =====================================================================================
//
// THE EXAM METHOD:  1. GATE (top of Q2.java)  2. CALLS (main)  3. SKELETON + compile  4. FORMULA
//
// Work these out yourself from Q2.java, D.java, I.java:
//   [ ] What does B extend? What does it implement? (look at the provided files)
//   [ ] Which modifiers does the gate demand (class B, field y, m1, m2, class N, field z, m3)?
//   [ ] B's constructor takes 2 ints. Which one belongs to the parent?
//   [ ] m1() must be WRITTEN in B (getDeclaredMethod). D's x is private, so how do you reach it?
//   [ ] b.new N(n[2]): inner or static nested?
//   Samples: "5 10 15" -> 15 / (upper case) / 30      "10 15 45" -> 25 / ... / 70
// -------------------------------------------------------------------------------------
// Your name, Reg no

// write class B here
''')

# =====================================================================================  Q3
ex("3a_Q3_pieces", "Q3", "C.java", r'''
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

public class C extends ___ {                         // LESSON 1
    private int w;                                   // gate: "Field w must be private"

    public C(int w) {
        this.w = w;
    }

    @Override
    public String ___() {                            // LESSON 2: which method does println call?
        return "Exception: C: " + ___;               // LESSON 2: the number to show
    }

    public Predicate<Integer> m1() {
        return v -> ___;                             // LESSON 3: true when v is even
    }

    public static E m2(int k) {
        return E.___()[k];                           // LESSON 4
    }

    public <T extends ___> double m3(T[] a) {        // LESSON 5
        double s = 0;
        for (T t : a) {                              // for-each: t = each element of a
            s += t.___();                            // LESSON 5: Number -> double
        }
        return s;
    }
}
''', ["Exception", "toString", "w", "v % 2 == 0", "values", "Number", "doubleValue"])

ex("3b_Q3_bodies", "Q3", "C.java", r'''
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
        ___
    }

    @Override
    public String toString() {
        ___
    }

    public Predicate<Integer> m1() {
        ___
    }

    public static E m2(int k) {
        ___
    }

    public <T extends Number> double m3(T[] a) {
        ___
    }
}
''', ["this.w = w;", 'return "Exception: C: " + w;', "return v -> v % 2 == 0;", "return E.values()[k];",
      "double s = 0; for (T t : a) s += t.doubleValue(); return s;"])

ex("3c_Q3_from_memory", "Q3", "C.java", r'''
// =====================================================================================
// STEP 3c · Q3 · FROM MEMORY                                       (target: 15 minutes)
// Write the WHOLE class C. Run:  python ../../case_tester.py Q3
// Stuck 5+ min: peek at ../../demo2324/_sol/C.java, close it, retype.
// =====================================================================================
//
// THE EXAM METHOD:  1. GATE (top of Q3.java)  2. CALLS (main)  3. SKELETON + compile  4. FORMULA
//
// Work these out from Q3.java and E.java:
//   [ ] "throw c" -> what must C extend?
//   [ ] What prints for the exception line? Which method do you override, and is it public?
//   [ ] c.m1().test(...) -> what does m1 return? Even -> true.   (needs an import!)
//   [ ] C.m2(k) returns an E: static? how do you get the k-th constant?
//   [ ] m3 is called with Integer[] AND Double[], the gate wants it GENERIC, the output looks like 9.0
//   Samples: "2 3 4 5 6 7" -> Exception: C: 2 / Odd / EE / 9.0 / 18.0
// -------------------------------------------------------------------------------------
// Your name, Reg no

// write class C here
''')

README = r'''# Guided training: the 2023-24 real final, step by step

Like DataCamp: each folder is one exercise. The **lesson is in the comments of the Java file**, right next to the blank it explains.
You don't need the tutorial for this part.

## How to do an exercise
1. In VS Code, open the exercise's Java file (e.g. `1a_Q1_modifiers/A.java`). Read the LESSON comments at the top.
2. Replace every `___` with code. Save (**Ctrl+S**).
3. Open a terminal **in that folder** and run:
   ```
   python ../../case_tester.py Q1        (Q2 for the 2x folders, Q3 for the 3x folders)
   ```
4. It tells you which blanks are still empty, or which tests fail and why. Fix, save, run again.
5. **10/10 passed** → go to the next folder.

Tip: in VS Code, right-click the folder → **Open in Integrated Terminal**. That puts the terminal in the right place.

## Order (the help fades out as you go)
| Folder | You do | Time |
|---|---|---|
| `1a_Q1_modifiers` | fill in single words (public/private) | 10 min |
| `1b_Q1_formula` | fill in the formulas, `static`, `replace` | 15 min |
| `1c_Q1_from_memory` | **write it all** | 8 min |
| `2a_Q2_structure` | fill in extends/implements/super/inner class | 20 min |
| `2b_Q2_bodies` | write the method bodies | 15 min |
| `2c_Q2_from_memory` | **write it all** | 12 min |
| `3a_Q3_pieces` | fill in exception, Predicate, enum, generics | 25 min |
| `3b_Q3_bodies` | write the method bodies | 15 min |
| `3c_Q3_from_memory` | **write it all** | 15 min |

**Stuck 5+ minutes?** Peek at the answer in `../demo2324/_sol/`, close it, then type it yourself. Don't copy-paste.

**Want to redo an exercise?** Every folder has `ORIGINAL_<file>.txt`, a clean copy. Copy its contents back into the .java file.

**Finished all 9?** Go to `../demo2324/` and write A, B and C from scratch in one sitting (target: 30 minutes).
That's exactly what tomorrow feels like.
'''

def build():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    open(os.path.join(OUT, "README.md"), "w", encoding="utf-8", newline="\n").write(README)
    for folder, q, fname, tpl, _ in EX:
        d = os.path.join(OUT, folder); os.makedirs(d)
        for f in NEEDS[q]: shutil.copy(os.path.join(DEMO, f), d)
        shutil.copytree(os.path.join(DEMO, "tests", q), os.path.join(d, "tests", q))
        open(os.path.join(d, fname), "w", encoding="utf-8", newline="\n").write(tpl)
        open(os.path.join(d, "ORIGINAL_" + fname.replace(".java", ".txt")), "w", encoding="utf-8", newline="\n").write(tpl)

def tester(d, q):
    r = subprocess.run([sys.executable, "-I", TESTER, q], cwd=d, capture_output=True, text=True, timeout=300)
    return (r.stdout + r.stderr).strip().splitlines()

def verify():
    ok = True
    for folder, q, fname, tpl, answers in EX:
        src = os.path.join(OUT, folder)
        # (1) untouched template must give the friendly message (blanks) or a compile error (memory)
        first = tester(src, q)[0]
        # (2) filled with the answers (or the reference solution) must pass 10/10
        tmp = tempfile.mkdtemp(); shutil.copytree(src, tmp, dirs_exist_ok=True)
        if answers is None:
            shutil.copy(os.path.join(DEMO, "_sol", fname), os.path.join(tmp, fname))
        else:
            it = iter(answers); filled = []
            for line in tpl.split("\n"):
                code, sep, comment = line.partition("//")
                n = code.count("___")
                for _ in range(n): code = code.replace("___", next(it), 1)
                filled.append(code + sep + comment)
            leftover = list(it)
            if leftover: print("  !! unused answers", leftover); ok = False
            open(os.path.join(tmp, fname), "w", encoding="utf-8").write("\n".join(filled))
        last = tester(tmp, q)[-1]
        shutil.rmtree(tmp, ignore_errors=True)
        good = last.startswith("10/10")
        ok &= good
        print(f"{folder:22s} untouched -> {first[:60]!r:64s} filled -> {last}")
    return ok

if __name__ == "__main__":
    build()
    sys.exit(0 if verify() else 1)
