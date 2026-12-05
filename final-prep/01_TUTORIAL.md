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

---

# Part E: THE 2023-24 REAL FINAL (sir's classroom demo), decoded
Folder: `demo2324/`. This is **last year's actual lab final**. Treat it as the closest thing to tomorrow's paper.
Sir's warning: "no guarantee of any resemblance". That's fair. But it's the same course, the same tester and the same rules, so the **shape** is the safest bet available.

## E0. What it changes vs. my earlier guesses
| I guessed | The demo shows |
|---|---|
| `P/E/I.java` = Parent / Exception / Interface | **`D.java`** = parent class, **`E.java` = an `enum`**, `I.java` = interface |
| complex hierarchies, init order, logs | **short formula puzzles**: each answer is 1–3 lines, found from the 10 sample I/Os |
| any visibility works | **a reflection gate runs BEFORE any output**: wrong modifier = 0/10 for that question |
| `System.out` drivers | `IO.println` / `IO.readln` (Java 25). `demo2324/IO.java` lets these drivers run on your JDK 24 |

**So: the mocks are harder than the real thing. That's good margin. The new risk is modifiers.**

## E1. The reflection gate: how to read it in 30 seconds
Every Q?.java starts with checks like these:
```java
Modifier.isPublic(A.class.getModifiers())                          -> public class A
Modifier.isPrivate(A.class.getDeclaredField("i").getModifiers())   -> private int i;   (exact name!)
A.class.getDeclaredMethod("m1", int.class)  isPublic               -> public ... m1(int ...)
C.class.getDeclaredMethod("m3", Number[].class) ...getTypeParameters().length == 0 -> must be GENERIC:
                                                                     public <T extends Number> ... m3(T[] a)
```
- **`getDeclared...` means "written in THIS class".** An inherited method doesn't count. In the demo, B must have its **own** `m1()`, otherwise it crashes with `NoSuchMethodException: B.m1()`.
- `Number[].class` is the parameter type **after erasure**. `<T extends Number> m3(T[])` erases to `m3(Number[])`. The generic check is why you can't just write `m3(Number[] a)` (you'd get `Error: Method m3 must be generic!`).
- **Default habit from now on:** `public class X`, **every field `private`**, **every method and constructor `public`**, inner classes `public`.
  That satisfies any gate he writes. It costs nothing, even when he doesn't check.

## E2. Q1 (10): static vs instance + a string transform
Driver: `A a = new A(n[0]); a.m1(n[1])` and `A.m2(s)` (**called on the class → static**).
Samples: `5 10 → 15`, `85 95 → 180`, so `m1 = i + k`. `bccaaeebac → bccbbeebbc`: every `a` becomes `b`.
```java
public class A {
    private int i;
    public A(int i) { this.i = i; }
    public int m1(int k) { return i + k; }
    public static String m2(String s) { return s.replace('a', 'b'); }
}
```
**Method:** for strings, line up input and output character by character and look at what changed. Usually it's `replace`, `toUpperCase`, `reverse`, `repeat`, or a `substring`.

## E3. Q2 (20): inheritance with a PRIVATE parent field + interface + inner class
Provided: `public class D { private int x; D(int x){...} public int m1(){ return x; } }` and `interface I { String m2(String s); }`.
Driver: `new B(n0, n1)`, `b.m1()`, `b.m2(s)`, `b.new N(n2).m3()`.
Samples: `5 10 15 → 15, UPPER, 30`; `10 15 45 → 25, ..., 70`. So m1 = x + y and m3 = z + m1().
```java
public class B extends D implements I {
    private int y;
    public B(int x, int y) { super(x); this.y = y; }
    @Override public int m1() { return super.m1() + y; }   // x is PRIVATE in D: reach it via super.m1()
    @Override public String m2(String s) { return s.toUpperCase(); }
    public class N {                                         // inner (not static): b.new N(...)
        private int z;
        public N(int z) { this.z = z; }
        public int m3() { return z + m1(); }                 // inner class calls the OUTER object's m1()
    }
}
```
- Writing `x` directly in B → **compile error** (private isn't visible in subclasses). Use `super.m1()`.
- Which classes to extend or implement isn't stated. **Deduce it:** a provided D with `m1()` plus samples that use `n[0]` inside m1 means `extends D`. A provided I with `m2(String)` means `implements I`.
- Use `@Override` on every override. If you mistype a name, the compiler tells you, instead of the method silently never running.

## E4. Q3 (20): exception + Predicate + enum + generics, one line each
Driver: `throw c; catch (C ex) { IO.println(ex); }`, then `c.m1().test(n1) ? "Even" : "Odd"`, `E e = C.m2(n2 % 10)`, `c.m3(Integer[])` and `c.m3(Double[])` print sums like `9.0`.
```java
import java.util.function.Predicate;
public class C extends Exception {                       // `throw c` -> C must be a Throwable
    private int w;
    public C(int w) { this.w = w; }
    @Override public String toString() { return "Exception: C: " + w; }   // default would print "C: ..."
    public Predicate<Integer> m1() { return v -> v % 2 == 0; }            // .test(int) -> boolean
    public static E m2(int k) { return E.values()[k]; }                    // 4 -> EE  (index from 0)
    public <T extends Number> double m3(T[] a) {
        double s = 0; for (T t : a) s += t.doubleValue(); return s;      // 2+3+4 -> 9.0
    }
}
```
- `IO.println(ex)` prints **toString()**. The default is `C: <message>`, so to get `Exception: C: 2` you override toString (drill X38).
- `.test(...)` means a **Predicate** (or IntPredicate). `.apply` means Function, `.get()` means Supplier, `.accept` means Consumer.
- `E.values()[k]`: the samples show `4 → EE` and `10 % 10 = 0 → AA`, which confirms indexing from 0.

---

## Part F: the new concepts the demo needs

### EN1. Enums (drills X31–X33)
```java
public enum E { AA, BB, CC }        // provided like this; each constant is an object
E.values()          // E[] {AA, BB, CC}, in declaration order
E.values()[k]       // k-th constant (0-based)      E.values().length -> 3
e.ordinal()         // index of e                   e.name() / println(e) -> "AA"
E.valueOf("BB")     // String -> constant. A bad name crashes with IllegalArgumentException
e1 == e2            // fine for enums (one object per constant)
switch (e) { case AA -> ...; default -> ...; }
```
Enums can have fields and constructors: `P(1), N(5); private final int c; Coin(int c){...}` (X32).

### G1. Generic methods with bounds (X34, X35)
```java
public <T extends Number> double m3(T[] a)   // accepts Integer[], Double[], Long[]...
    t.doubleValue() / t.intValue()            // the methods you get from Number
public static <T> T first(T[] a) { return a[0]; }
public <T extends Comparable<T>> T max(T a, T b) { return a.compareTo(b) >= 0 ? a : b; }
```
- `<T ...>` goes **before** the return type.
- `int[]` is **not** `Integer[]`. Generics only work with object types (X35).
- A sum of doubles prints `9.0`, not `9`. If the output shows `.0`, return `double`.

### G2. Generic classes (X36)
`class Box<T> { private T v; ... }` → `new Box<>("x")`. A static method can't use the class's `T`; give it its own `<T>`.

### F1. java.util.function: the 4 that matter (X37)
| Type | Method | Lambda | Use |
|---|---|---|---|
| `Predicate<T>` | `test(T) → boolean` | `v -> v % 2 == 0` | yes/no checks; `.negate() .and() .or()` |
| `Function<T,R>` | `apply(T) → R` | `x -> x * x` | transform; `.andThen()` |
| `Supplier<T>` | `get() → T` | `() -> "hi"` | produce a value |
| `Consumer<T>` | `accept(T)` | `x -> list.add(x)` | do something (**not print**, in your files!) |
Plus `BiFunction<A,B,R>` `apply(a,b)`, `IntPredicate` `test(int)`, `UnaryOperator<T>`. Import them: `import java.util.function.*;`

### V2. Your object IS the exception (X38)
`throw c;` works only if C extends Exception, RuntimeException or Throwable. `e == c` is true (it's the same object).
If his driver has `throw c` inside a `try` with **no `throws` on your methods**, either Exception or RuntimeException works (the demo passes 10/10 with both).
