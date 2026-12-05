# Drills: predict the output (or the compile error)

Rules: **don't run anything.** Write your answer on paper, then open the answer.
Every answer was produced by actually compiling and running the code (`_make_drills.py`).
Every snippet sits inside `public class Xnn { ... }`, which is why nested classes are `static class`. Treat them as normal top-level classes (in the answers, the wrapper prefix `Xnn$` has been removed from class names, so `MyEx` prints the way it would in your own file).
Score: **32+/38 means you're ready.** For each miss, reread the tag's section in `01_TUTORIAL.md`.

---

**X01** [E2 finally vs return]
```java
static int f() {
    try { return 1; }
    finally { System.out.println("fin"); }
}
public static void main(String[] a) { System.out.println(f()); }
```
<details><summary>answer</summary>

```
fin
1
```
</details>

**X02** [E2 return inside finally]
```java
static int f() {
    try { throw new RuntimeException("x"); }
    catch (RuntimeException e) { return 2; }
    finally { return 3; }
}
public static void main(String[] a) { System.out.println(f()); }
```
<details><summary>answer</summary>

```
3
```
</details>

**X03** [E2 finally changes the variable, not the returned value]
```java
static int f() {
    int x = 1;
    try { return x; }
    finally { x = 99; }
}
public static void main(String[] a) { System.out.println(f()); }
```
<details><summary>answer</summary>

```
1
```
</details>

**X04** [E1 toString vs getMessage (2021 Q3 trap!)]
```java
public static void main(String[] a) {
    try { int z = 5 / 0; }
    catch (ArithmeticException e) { System.out.println(e); System.out.println(e.getMessage()); }
    try { throw new ArithmeticException(); }
    catch (ArithmeticException e) { System.out.println(e); System.out.println(e.getMessage()); }
}
```
<details><summary>answer</summary>

```
java.lang.ArithmeticException: / by zero
/ by zero
java.lang.ArithmeticException
null
```
</details>

**X05** [E3 custom exception default toString]
```java
static class MyEx extends Exception { MyEx(String m) { super(m); } }
public static void main(String[] a) {
    System.out.println(new MyEx("boom"));
    System.out.println(new MyEx(null));
    System.out.println(new MyEx("boom").getMessage());
}
```
<details><summary>answer</summary>

```
MyEx: boom
MyEx
boom
```
</details>

**X06** [E3 his L08 class Q: toString overridden (compare with getMessage)]
```java
static class Q extends Exception {
    Q() { super("MSG"); }
    public String toString() { return "DiffMSG"; }
}
public static void main(String[] a) {
    try { throw new Q(); }
    catch (Q q) { System.out.println(q); System.out.println(q.getMessage()); }
}
```
<details><summary>answer</summary>

```
DiffMSG
MSG
```
</details>

**X07** [E1 checked exception not declared: compiles?]
```java
static class Bad extends Exception {}
static void f() { throw new Bad(); }
public static void main(String[] a) { f(); }
```
<details><summary>answer</summary>

```
COMPILE ERROR
error: unreported exception Bad; must be caught or declared to be thrown
```
</details>

**X08** [E1 same but extends RuntimeException: compiles? output?]
```java
static class Bad extends RuntimeException {}
static void f() { throw new Bad(); }
public static void main(String[] a) {
    try { f(); } catch (Bad b) { System.out.println("caught " + b); }
}
```
<details><summary>answer</summary>

```
caught Bad
```
</details>

**X09** [E6 catch order: compiles?]
```java
public static void main(String[] a) {
    try { int x = 1 / 0; }
    catch (Exception e) { System.out.println("E"); }
    catch (ArithmeticException e) { System.out.println("A"); }
}
```
<details><summary>answer</summary>

```
COMPILE ERROR
error: exception ArithmeticException has already been caught
```
</details>

**X10** [E6 multi-catch with related types: compiles?]
```java
public static void main(String[] a) {
    try { int x = 1 / 0; }
    catch (RuntimeException | ArithmeticException e) { System.out.println(e); }
}
```
<details><summary>answer</summary>

```
COMPILE ERROR
error: Alternatives in a multi-catch statement cannot be related by subclassing
  Alternative ArithmeticException is a subclass of alternative RuntimeException
```
</details>

**X11** [E2 nested try: who catches?]
```java
public static void main(String[] args) {
    try {
        try { int[] a = new int[2]; a[5] = 1; }
        catch (ArithmeticException e) { System.out.println("inner"); }
        finally { System.out.println("inner finally"); }
        System.out.println("after inner");
    } catch (RuntimeException e) {
        System.out.println("outer " + e.getClass().getSimpleName());
    }
    System.out.println("end");
}
```
<details><summary>answer</summary>

```
inner finally
outer ArrayIndexOutOfBoundsException
end
```
</details>

**X12** [E4 throwing from catch, with a cause]
```java
public static void main(String[] args) {
    try {
        try { throw new IllegalStateException("A"); }
        catch (IllegalStateException e) { throw new RuntimeException("B", e); }
        finally { System.out.println("F"); }
    } catch (RuntimeException e) {
        System.out.println(e.getMessage() + " " + e.getCause().getMessage());
        System.out.println(e.getCause());
    }
}
```
<details><summary>answer</summary>

```
F
B A
java.lang.IllegalStateException: A
```
</details>

**X13** [E4 two ways to attach a cause]
```java
public static void main(String[] args) {
    RuntimeException r = new RuntimeException("top", new ArithmeticException("root"));
    System.out.println(r);
    System.out.println(r.getCause());
    Exception e2 = new Exception("x");
    e2.initCause(new NullPointerException());
    System.out.println(e2.getCause());
    System.out.println(new Exception("y").getCause());
}
```
<details><summary>answer</summary>

```
java.lang.RuntimeException: top
java.lang.ArithmeticException: root
java.lang.NullPointerException
null
```
</details>

**X14** [E2 rethrow + finally (his L08 class A)]
```java
static void m() {
    try { throw new ArithmeticException("AR"); }
    catch (ArithmeticException e) { System.out.println("CT"); throw e; }
    finally { System.out.println("F"); }
}
public static void main(String[] args) {
    try { m(); } catch (Exception e) { System.out.println("main got " + e.getMessage()); }
    System.out.println("end");
}
```
<details><summary>answer</summary>

```
CT
F
main got AR
end
```
</details>

**X15** [E2 System.exit vs finally (his L08)]
```java
public static void main(String[] args) {
    try { System.out.println("T"); System.exit(0); }
    finally { System.out.println("F"); }
}
```
<details><summary>answer</summary>

```
T
```
</details>

**X16** [E2 uncaught: does finally run? does 'never' print?]
```java
public static void main(String[] args) {
    try { System.out.println("t"); int[] x = new int[1]; x[3] = 0; }
    finally { System.out.println("f"); }
    System.out.println("never");
}
```
<details><summary>answer</summary>

```
t
f
(then crashes, stderr:) Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 3 out of bounds for length 1
```
</details>

**X17** [E5 try-with-resources order]
```java
static class R implements AutoCloseable {
    String n;
    R(String n) { this.n = n; System.out.println("open " + n); }
    public void close() { System.out.println("close " + n); }
}
public static void main(String[] args) {
    try (R a = new R("a"); R b = new R("b")) {
        System.out.println("body");
        throw new RuntimeException("x");
    } catch (RuntimeException e) {
        System.out.println("catch " + e.getMessage());
    } finally {
        System.out.println("finally");
    }
}
```
<details><summary>answer</summary>

```
open a
open b
body
close b
close a
catch x
finally
```
</details>

**X18** [E7 overriding + throws: compiles?]
```java
static class P { void m() {} }
static class C extends P { void m() throws Exception {} }
public static void main(String[] a) {}
```
<details><summary>answer</summary>

```
COMPILE ERROR
error: m() in C cannot override m() in P
  overridden method does not throw Exception
```
</details>

**X19** [E1 which catch runs? (order matters)]
```java
static class MyEx extends IllegalArgumentException { MyEx(String m) { super(m); } }
public static void main(String[] args) {
    for (int n = 0; n < 3; n++) {
        try {
            if (n == 0) throw new MyEx("m");
            if (n == 1) throw new IllegalArgumentException("i");
            Integer.parseInt("abc");
        } catch (MyEx e) { System.out.println(n + " MyEx " + e.getMessage());
        } catch (IllegalArgumentException e) { System.out.println(n + " IAE " + e.getClass().getSimpleName());
        }
    }
}
```
<details><summary>answer</summary>

```
0 MyEx m
1 IAE IllegalArgumentException
2 IAE NumberFormatException
```
</details>

**X20** [I1 two defaults clash: how to resolve]
```java
interface X { default String hi() { return "X"; } }
interface Y { default String hi() { return "Y"; } }
static class Z implements X, Y {
    public String hi() { return X.super.hi() + Y.super.hi(); }
}
public static void main(String[] a) { System.out.println(new Z().hi()); }
```
<details><summary>answer</summary>

```
XY
```
</details>

**X21** [I1 static interface method via object: compiles?]
```java
interface S { static int k() { return 1; } }
static class T implements S {}
public static void main(String[] a) { System.out.println(new T().k()); }
```
<details><summary>answer</summary>

```
COMPILE ERROR
error: cannot find symbol
  symbol:   method k()
  location: class T
```
</details>

**X22** [I1 forgot public: compiles?]
```java
interface G { int f(); }
static class H implements G { int f() { return 1; } }
public static void main(String[] a) { System.out.println(new H().f()); }
```
<details><summary>answer</summary>

```
COMPILE ERROR
error: f() in H cannot implement f() in G
  attempting to assign weaker access privileges; was public
```
</details>

**X23** [I4 interface constant vs class field]
```java
interface K { int N = 10; }
static class M implements K { int N = 20; int get() { return N + K.N; } }
public static void main(String[] a) {
    K k = new M();
    System.out.println(K.N + " " + ((M) k).N + " " + new M().get());
}
```
<details><summary>answer</summary>

```
10 20 30
```
</details>

**X24** [I2 lambda + default method returning a lambda]
```java
interface Op {
    int ap(int a, int b);
    default Op twice() { return (a, b) -> 2 * ap(a, b); }
}
public static void main(String[] args) {
    Op add = (a, b) -> a + b;
    System.out.println(add.ap(2, 3) + " " + add.twice().ap(2, 3) + " " + add.twice().twice().ap(1, 1));
}
```
<details><summary>answer</summary>

```
5 10 8
```
</details>

**X25** [I3 Comparable with a tie-breaker]
```java
static class P implements Comparable<P> {
    String n; int v;
    P(String n, int v) { this.n = n; this.v = v; }
    public int compareTo(P o) { return v != o.v ? o.v - v : n.compareTo(o.n); }
    public String toString() { return n + v; }
}
public static void main(String[] args) {
    P[] a = { new P("b", 2), new P("a", 2), new P("c", 5) };
    java.util.Arrays.sort(a);
    System.out.println(java.util.Arrays.toString(a));
}
```
<details><summary>answer</summary>

```
[c5, a2, b2]
```
</details>

**X26** [N1 equals OVERLOAD instead of override]
```java
static class B {
    int x; B(int x) { this.x = x; }
    public boolean equals(B o) { return o.x == x; }
}
public static void main(String[] args) {
    B b = new B(1); Object o = new B(1);
    System.out.println(b.equals(new B(1)) + " " + o.equals(new B(1)) + " " + b.equals(o));
}
```
<details><summary>answer</summary>

```
true false false
```
</details>

**X27** [N2 anonymous class captures outer state]
```java
interface Cnt { int next(); }
static int base = 10;
static Cnt make() {
    return new Cnt() {
        int c = 0;
        public int next() { return base + (++c); }
    };
}
public static void main(String[] args) {
    Cnt a = make(), b = make();
    a.next(); a.next();
    base = 100;
    System.out.println(a.next() + " " + b.next());
}
```
<details><summary>answer</summary>

```
103 101
```
</details>

**X28** [S1 String is immutable, StringBuilder is not]
```java
public static void main(String[] args) {
    String s = "ab"; s.concat("c"); s.toUpperCase();
    StringBuilder sb = new StringBuilder("ab"); sb.append("c").reverse();
    String t = "a" + "b";
    System.out.println(s + " " + sb + " " + (s == t) + " " + (s == new String("ab")) + " " + s.equals(new String("ab")));
}
```
<details><summary>answer</summary>

```
ab cba true false true
```
</details>

**X29** [T1 start() vs run()]
```java
public static void main(String[] args) throws InterruptedException {
    Thread t = new Thread(() -> System.out.println(Thread.currentThread().getName()), "worker");
    t.run();
    t.start();
    t.join();
}
```
<details><summary>answer</summary>

```
main
worker
```
</details>

**X30** [T1 join makes it deterministic; thread states]
```java
static class W extends Thread {
    int sum;
    W(String n) { super(n); }
    public void run() { for (int i = 1; i <= 100; i++) sum += i; }
}
public static void main(String[] args) throws InterruptedException {
    W w = new W("w1");
    System.out.println(w.getState());
    w.start(); w.join();
    System.out.println(w.getName() + " " + w.sum + " " + w.getState());
}
```
<details><summary>answer</summary>

```
NEW
w1 5050 TERMINATED
```
</details>

**X31** [EN1 enum basics (demo Q3: E.values()[k])]
```java
enum Lv { LOW, MID, HIGH }
public static void main(String[] a) {
    Lv v = Lv.values()[2];
    System.out.println(v + " " + v.ordinal() + " " + Lv.valueOf("MID").ordinal() + " " + Lv.values().length + " " + v.name().toLowerCase());
}
```
<details><summary>answer</summary>

```
HIGH 2 1 3 high
```
</details>

**X32** [EN1 enum with a field + constructor]
```java
enum Coin {
    P(1), N(5), D(10);
    private final int c;
    Coin(int c) { this.c = c; }
    int cents() { return c; }
}
public static void main(String[] a) {
    int t = 0;
    for (Coin k : Coin.values()) t += k.cents();
    System.out.println(t + " " + Coin.D.compareTo(Coin.P) + " " + (Coin.N == Coin.valueOf("N")));
}
```
<details><summary>answer</summary>

```
16 2 true
```
</details>

**X33** [EN1 valueOf with a bad name]
```java
enum Lv { LOW, MID, HIGH }
public static void main(String[] a) {
    System.out.println(Lv.valueOf("TOP"));
}
```
<details><summary>answer</summary>

```
(then crashes, stderr:) Exception in thread "main" java.lang.IllegalArgumentException: No enum constant Lv.TOP
```
</details>

**X34** [G1 bounded generic method (demo Q3: m3)]
```java
static <T extends Number> double sum(T[] a) {
    double s = 0;
    for (T t : a) s += t.doubleValue();
    return s;
}
public static void main(String[] args) {
    Integer[] i = {1, 2, 3};
    Double[] d = {1.5, 2.5};
    System.out.println(sum(i) + " " + sum(d) + " " + (int) sum(i));
}
```
<details><summary>answer</summary>

```
6.0 4.0 6
```
</details>

**X35** [G1 int[] is not Integer[]: compiles?]
```java
static <T extends Number> double sum(T[] a) { return 0; }
public static void main(String[] args) {
    System.out.println(sum(new int[]{1, 2}));
}
```
<details><summary>answer</summary>

```
COMPILE ERROR
error: method sum in class X35 cannot be applied to given types;
  required: T[]
  found:    int[]
  reason: inference variable T has incompatible bounds
  equality constraints: int
  upper bounds: Number
  where T is a type-variable:
  T extends Number declared in method <T>sum(T[])
```
</details>

**X36** [G2 generic class + a generic method inside]
```java
static class Box<T> {
    private T v;
    Box(T v) { this.v = v; }
    T get() { return v; }
    <R> Box<R> map(java.util.function.Function<T, R> f) { return new Box<>(f.apply(v)); }
}
public static void main(String[] args) {
    Box<String> b = new Box<>("java");
    System.out.println(b.get().length() + " " + b.map(String::length).get() + " " + b.map(s -> s + "!").get());
}
```
<details><summary>answer</summary>

```
4 4 java!
```
</details>

**X37** [F1 Predicate / Function / Supplier / BiFunction (demo Q3: m1().test)]
```java
public static void main(String[] args) {
    java.util.function.Predicate<Integer> even = v -> v % 2 == 0;
    java.util.function.Predicate<Integer> pos = v -> v > 0;
    System.out.println(even.test(4) + " " + even.negate().test(4) + " " + even.and(pos).test(-2) + " " + even.or(pos).test(-3));
    java.util.function.Function<Integer, Integer> sq = x -> x * x;
    java.util.function.Supplier<String> hi = () -> "hi";
    java.util.function.BiFunction<Integer, Integer, Integer> add = (a, b) -> a + b;
    System.out.println(sq.apply(5) + " " + hi.get() + " " + add.apply(2, 3) + " " + sq.andThen(x -> x + 1).apply(3));
}
```
<details><summary>answer</summary>

```
true false false false
25 hi 5 10
```
</details>

**X38** [V2 your object IS the exception (demo Q3: throw c)]
```java
static class C extends Exception {
    private int w;
    C(int w) { this.w = w; }
    public String toString() { return "Exception: C: " + w; }
}
public static void main(String[] args) {
    C c = new C(7);
    try { throw c; }
    catch (C e) { System.out.println(e + " | " + e.getMessage() + " | " + (e == c)); }
}
```
<details><summary>answer</summary>

```
Exception: C: 7 | null | true
```
</details>
