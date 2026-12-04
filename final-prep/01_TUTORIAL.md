# Tutorial: the 70-minute method, the real 2021 final, then the new concepts

**Already covered in `lab2-prep`:** Q1-type material (constructors, init order, hiding vs overriding, static, nested classes).
That work still counts. If init order or hiding feels shaky, reread `lab2-prep/03_TUTORIAL.md` C1–C6 and redo drills D01–D18 there.
**This file teaches what's new for the final:** exceptions (all of Q3), deeper interfaces (Q2), and the no-print format.

The section tags (E1, I2, …) match the drills in `02_DRILLS.md`.

---

## Part A: the 70-minute algorithm

```
min 0-5    SETUP. Auto Save ON. RegNo folder. 7z x Question.7z. Copy files in. Name/Reg comment.
           Skim all 3 questions. Pick the order: the one you "see" fastest goes first.

per question (budget: Q1 ~18 min, Q2 ~24, Q3 ~24):
  READ (3)     Go down main() line by line and list every member it touches on YOUR class:
                 new A(n)            -> constructor A(int)
                 x.f(k) + " "        -> method f(int), returns something printable
                 String.format("%.2f", s.area())   -> returns double
                 A.made()            -> STATIC method
                 b.new Counter()     -> INNER class      new B.Pair() -> STATIC nested class
                 I.Shape s = o       -> B implements I.Shape
                 catch (E e) around C.check(v)  -> check(...) throws E   (E is checked?)
                 e instanceof F      -> YOU must create class F
                 try (C c = ...)     -> C implements AutoCloseable
  SKELETON (3) Every member with a dummy body. COMPILE. (javac Q1.java)
  FILL         Make the sample output match, line by line, top to bottom.
  TEST         case_tester. Read the FIRST failing case only. Fix it. Repeat.

last 5 min  Search each file for System.out and delete every hit. Make sure the files are saved.
            Delete case_tester* and *.class. Turn the monitor off.
```

### Why "skeleton + compile first" is worth more than anything else
The tester runs 10 cases. Each one passed is about 10% of that question's marks.
A file that **compiles** with 3 correct methods scores something. A perfect file with one missing `;` scores **zero**.
**Never leave a question with a non-compiling file. Comment out the broken part.**

### The no-print rule changes how he must test things
In 2021 your class could print. In 2026 it can't, so anything about "order" or "what happened" has to come back to his driver as:
- a **return value** (`return v * 2;`)
- a **log** he reads: `P.log.append("Ai ");` or `C.log.append(...)` (Mock 2 does this)
- an **exception you throw** (he prints it in his `catch`). That's why **`toString()`/`getMessage()` exact format matters** (E1, E3).

So when the output shows text, ask: is he printing my **returned String**, my **object's toString()**, or my **exception's toString()**?

---

## Part B: walkthrough of the REAL 2021 final (verified: the solutions below reproduce his output exactly)

### 2021 Q1 (`AQ1.java`)
Provided: `abstract class A { int i; A(int i){...} int m(int j){return i+j;} abstract int m2(int j,int k); void m4(){} }`, `class B extends A`.

| Line in main / output | What it tells you |
|---|---|
| `C c = new C(10, 20)` is the first line, but the output starts `Exam Started`, `Data Loaded` | static block ("Exam Started") + instance block or ctor ("Data Loaded") |
| last line `new C(100,200)` prints only `Data Loaded` | the static block runs **once**, the instance block runs on every `new` |
| `A a = c; a.i` prints `10` | `C(int i, int j)` calls `super(i)`. The 20 isn't needed anywhere. |
| `a.m(15)` = 25 = 10 + 15 | `m` is **not** overridden (A's version is fine) |
| `c.m2(6,6)` = 72 | C must implement abstract `m2`. 72 = 6·6·2 |
| `a.m4()` prints 20, then after `c.i+=10` prints 30, then after `a.i+=10` prints 40 | m4 is overridden (A's is empty) and prints `i + 10`. **Both `c.i` and `a.i` hit the same field**, so C must NOT declare its own `i` |

```java
class C extends A {
    static { System.out.println("Exam Started"); }
    { System.out.println("Data Loaded"); }
    C(int i, int j) { super(i); }
    int m2(int x, int y) { return x * y * 2; }
    void m3(String s) { System.out.println("Hello " + s); }
    void m4() { System.out.println(i + 10); }
}
```
**Lesson:** the output "Main Start" comes *after* "Exam Started". The class loads when it's first used, not when the program starts.

### 2021 Q3 (`AQ3.java`): read every catch block BEFORE writing anything
His main has: an outer try with `catch (ArithmeticException | NullPointerException)`, `catch (NewExc)`, `catch (Exception)`,
and an inner try with `catch (ArrayIndexOutOfBoundsException)`. Both print `ex`, then `Cause:` if a cause exists.

| Output | Deduction |
|---|---|
| `Exception = java.lang.ArithmeticException` (**no** `: / by zero`) | `a()` throws `new ArithmeticException()` **with no message**. `1/0` would give the wrong output! (E1) |
| `Exception = java.lang.NullPointerException` + `Cause: java.lang.ArithmeticException` | `b()` throws an NPE whose cause is set using `initCause` (NPE has no (msg, cause) constructor) (E4) |
| `Exception is java.lang.ArrayIndexOutOfBoundsException: Index Out!` | `c()` throws an AIOOBE with that message, caught by the **inner** catch |
| `New Exception: New Exception: 0` for case 3, `...: 4`, `...: 5` | `d()` throws `new NewExc()` (default 0). `NewExc(int n)` has message `"New Exception: "+n` **and** an overridden `toString()` that adds another `"New Exception: "` (E3) |
| `catch (NewExc ex)` is next to `catch (Exception ex)` | NewExc extends Exception (checked), so `d()` needs `throws NewExc` (E1) |

```java
class Exc {
    static void a() { throw new ArithmeticException(); }
    static void b() { NullPointerException n = new NullPointerException();
                      n.initCause(new ArithmeticException()); throw n; }
    static void c() { throw new ArrayIndexOutOfBoundsException("Index Out!"); }
    static void d() throws NewExc { throw new NewExc(); }
}
class NewExc extends Exception {
    NewExc() { this(0); }
    NewExc(int n) { super("New Exception: " + n); }
    public String toString() { return "New Exception: " + getMessage(); }
}
```
**Lesson:** for exception questions, the output text tells you exactly **which class**, **which message (or none)**, **which cause**, and **whether toString was overridden**.
Compare each output line against the default format `fully.qualified.ClassName: message`. Wherever it differs, something was overridden or customised.

(2021 Q2 was packages + nested interfaces. The 2026 file list, `Q1-3 + P/E/I` flat in one folder, makes packages unlikely. Section I covers the interface half.)

---

## Part C: the concepts, each with the trap he likes

### E1. The exception family tree (memorise it)
```
Throwable
├── Error                       (don't touch)
└── Exception                   CHECKED  -> you must catch it or declare `throws`
    ├── IOException, ...        CHECKED
    └── RuntimeException        UNCHECKED -> no `throws` needed
        ├── ArithmeticException          (1/0 -> message "/ by zero")
        ├── NullPointerException
        ├── IllegalArgumentException
        │     └── NumberFormatException   (Integer.parseInt("abc") or parseInt(null))
        ├── IllegalStateException
        └── IndexOutOfBoundsException
              └── ArrayIndexOutOfBoundsException  (message "Index 5 out of bounds for length 2")
```
- `class E extends Exception` → any method that throws it needs `throws E`. If his driver wraps your call in `try { } catch (E e)`, that's a hint it's checked.
- `class E extends RuntimeException` → no `throws` needed (you may still add it).
- **Formats:** `e.toString()` = `java.lang.ArithmeticException: / by zero`. `e.getMessage()` = `/ by zero`.
  **With no message:** toString = `java.lang.ArithmeticException` (no colon), and getMessage = `null`.
  `println(e)` and `"..." + e` both call toString().

### E2. try / catch / finally flow
```java
try { A; B; C; }          // if B throws, C is SKIPPED
catch (X e) { ... }       // the FIRST matching catch runs (top to bottom); others are skipped
finally { ... }           // ALWAYS runs: after try, after catch, even after `return` / a rethrow
after();                  // runs only if the exception was handled (or none happened)
```
- `return` in try → finally runs → then it returns. The finally can't change a returned **primitive** value (X03).
- `return` **in** finally overrides everything, even a thrown exception (X02). It's ugly, but he might test it.
- No matching catch → finally runs → the exception travels up to the caller's try (X11, X16).
- `System.exit(0)` is the only thing that skips finally (X15, from his L08).
- Throwing inside a catch: finally still runs, then the new exception goes up (X12, X14).

### E3. Writing a custom exception: the 4 templates
```java
class E1 extends Exception {                    // 1. message only
    E1(String m) { super(m); }                  //    toString -> "E1: m"
}
class E2 extends Exception {                    // 2. extra field
    int code;
    E2(String m, int code) { super(m); this.code = code; }
}
class E3 extends RuntimeException {             // 3. with a cause
    E3(String m, Throwable cause) { super(m, cause); }
}
class E4 extends Exception {                    // 4. custom text
    E4(int n) { super("Bad: " + n); }
    public String toString() { return "E4[" + getMessage() + "]"; }  // must be PUBLIC
    // or override getMessage() instead, but then toString shows "E4: " + yourMessage
}
```
- A subclass of a provided exception (`class F extends E`) has to call one of **E's constructors** via `super(...)`. Check which ones E actually has.
- A custom class prints **without a package**: `E: root`, while library classes print `java.lang.X: ...`.

### E4. Causes (chaining)
```java
throw new RuntimeException("wrapped", e);             // constructor with a cause
Exception x = new Exception("x"); x.initCause(e);     // or attach it later (only once!)
e.getCause()                                          // null when no cause was set
```
`NullPointerException`, `ArithmeticException` and `ArrayIndexOutOfBoundsException` have **no (msg, cause) constructor**, so use `initCause`.

### E5. try-with-resources
```java
class C implements AutoCloseable {
    public void close() { ... }          // public! (interface method). Doesn't have to declare throws.
}
try (C a = new C("a"); C b = new C("b")) { body }
catch (...) { } finally { }
```
Order: **open a → open b → body → close b → close a → catch → finally.**
Resources close in **reverse** order and **before** catch runs (X17, Mock 2 Q3).

### E6. catch rules (compile errors he loves)
- A subclass catch **below** its superclass catch → "has already been caught" (X09). Specific types go first.
- Multi-catch `catch (A | B e)`: A and B must not be parent/child (X10). Inside it, `e` is effectively final.

### E7. Overriding + exceptions
An overriding method **cannot throw new or broader checked exceptions** than the parent's version (X18).
It *can* throw unchecked ones, or none at all.

---

### I1. Interfaces: the rules that break compilation
```java
interface I {
    int BASE = 100;                       // = public static final. Use it as BASE or I.BASE
    int calc(int a, int b);               // = public abstract
    default String show() { ... }         // inherited, may override (must be public)
    static int twice(int v) { ... }       // call ONLY as I.twice(..). NOT inherited (X21)
    private int helper() { ... }          // Java 9+, only usable inside I
    interface Shape { double area(); }    // nested interface: implement as I.Shape
}
```
- **Every method you implement from an interface must be `public`** (X22). Forgetting it is the most common reason a whole question fails to compile.
- If two interfaces give the same default method, you **must** override it, and you can pick one with `X.super.hi()` (X20).
- A class can `extends` one class and `implements` many: `class B extends P implements I, I.Shape, Comparable<B>`.
  `extends` comes **first**.
- An abstract class can implement an interface **without** implementing its methods. The first concrete child must implement them.

### I2. Functional interfaces and lambdas
An interface with exactly **one abstract method** (defaults and statics don't count) can be written as a lambda:
```java
I lam = (x, y) -> x - y;        // implements calc
lam.show(3, 4)                  // defaults work on lambdas too
```
If his driver does `I lam = (x,y)->...` then **don't add a second abstract method to I**. (You can't anyway, since I is provided.)

### I3. Comparable and Comparator (for `Arrays.sort`, `Collections.sort`)
```java
class B implements Comparable<B> {
    public int compareTo(B o) { return side - o.side; }     // ascending
    // descending: o.side - side      by String: name.compareTo(o.name)
    // tie-break:  return v != o.v ? o.v - v : n.compareTo(o.n);   (X25)
}
```
If his driver sorts your objects and you don't implement Comparable, the program **crashes at runtime** with ClassCastException. It still compiles.

### I4. Constants vs fields
An interface constant can be hidden by a class field with the same name. `K.N` always means the interface's value (X23).

### N1. equals / toString / hashCode signatures (copy these exactly)
```java
public String toString() { return "B[" + side + "]"; }
public boolean equals(Object o) {                    // Object! not B
    if (!(o instanceof B)) return false;             // handles null and other types
    B b = (B) o;
    return side == b.side;
}
public int hashCode() { return side; }               // only needed for HashSet/HashMap keys
```
`equals(B o)` is an **overload**. It works when the declared type is B and silently fails through an `Object` reference (X26).

### N2. Inner / static nested / anonymous: the quick table
| Driver code | What to write | Can see outer fields? |
|---|---|---|
| `b.new Counter()` | `class Counter { }` inside B | yes, directly (or `B.this.x`) |
| `new B.Pair(1,2)` | `static class Pair { }` inside B | only static ones |
| `b.twin()` returns an `I` | `return new I() { public ... };` | yes, `B.this.id()` |
| `c.m2(25).k` | method `Inner m2(int k){ return new Inner(k); }` | yes |
An anonymous class can keep its **own state** between calls (X27).

### S1. Strings (formula outputs often involve them)
- Strings are **immutable**: `s.toUpperCase();` alone does nothing. Use `s = s.toUpperCase();` (X28).
- `new StringBuilder(s).reverse().toString()`, `s.repeat(3)`, `s.charAt(i)`, `s.length()`, `String.valueOf(n)`, `s.substring(a,b)`, `s.replace('a','b')`, `s.indexOf("x")`, `s.contains("x")`.
- `String.format("%.2f", d)` rounds to 2 places. `"%03d"` pads with zeros. If his output shows `9.00`, he formats a `double` you returned.
- `==` compares references. Literals are shared, so `"ab" == "a"+"b"` is true, but `new String` is a different object. **Use `.equals`.**

### T1. Threads (insurance only)
```java
class W extends Thread { W(String n){ super(n); } public void run(){ ... } }    // way 1
new Thread(() -> { ... }, "name")                                              // way 2 (Runnable)
t.start();   // NEW thread runs run()        t.run();  // just a normal call, on main (X29)
t.join();    // wait for it to finish, the only way the output is deterministic (X30)
synchronized void inc() { c++; }   // shared counter between threads
```
Thread states: `NEW` → `start()` → `RUNNABLE` → … → `TERMINATED`. `run()` must be `public void run()`.

---

## Part D: how to study the mocks' answer files
Each `_sol/*.java` has a comment on **every line that's a trap**. After a mock:
1. For each failed test, find the line in `_sol` that fixes it, then find its tag in this file.
2. Close `_sol`. Delete your file. Rewrite it **from memory**. Only that counts as learning it.
