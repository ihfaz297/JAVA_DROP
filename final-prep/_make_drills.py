"""Maintainer script: compiles + runs every drill, writes 02_DRILLS.md with REAL outputs.  python _make_drills.py"""
import os, re, subprocess, tempfile

D = []  # (id, tag, code)
def d(tag, code): D.append((f"X{len(D)+1:02d}", tag, code.strip("\n")))

d("E2 finally vs return", r'''
static int f() {
    try { return 1; }
    finally { System.out.println("fin"); }
}
public static void main(String[] a) { System.out.println(f()); }''')

d("E2 return inside finally", r'''
static int f() {
    try { throw new RuntimeException("x"); }
    catch (RuntimeException e) { return 2; }
    finally { return 3; }
}
public static void main(String[] a) { System.out.println(f()); }''')

d("E2 finally changes the variable, not the returned value", r'''
static int f() {
    int x = 1;
    try { return x; }
    finally { x = 99; }
}
public static void main(String[] a) { System.out.println(f()); }''')

d("E1 toString vs getMessage (2021 Q3 trap!)", r'''
public static void main(String[] a) {
    try { int z = 5 / 0; }
    catch (ArithmeticException e) { System.out.println(e); System.out.println(e.getMessage()); }
    try { throw new ArithmeticException(); }
    catch (ArithmeticException e) { System.out.println(e); System.out.println(e.getMessage()); }
}''')

d("E3 custom exception default toString", r'''
static class MyEx extends Exception { MyEx(String m) { super(m); } }
public static void main(String[] a) {
    System.out.println(new MyEx("boom"));
    System.out.println(new MyEx(null));
    System.out.println(new MyEx("boom").getMessage());
}''')

d("E3 his L08 class Q: toString overridden (compare with getMessage)", r'''
static class Q extends Exception {
    Q() { super("MSG"); }
    public String toString() { return "DiffMSG"; }
}
public static void main(String[] a) {
    try { throw new Q(); }
    catch (Q q) { System.out.println(q); System.out.println(q.getMessage()); }
}''')

d("E1 checked exception not declared: compiles?", r'''
static class Bad extends Exception {}
static void f() { throw new Bad(); }
public static void main(String[] a) { f(); }''')

d("E1 same but extends RuntimeException: compiles? output?", r'''
static class Bad extends RuntimeException {}
static void f() { throw new Bad(); }
public static void main(String[] a) {
    try { f(); } catch (Bad b) { System.out.println("caught " + b); }
}''')

d("E6 catch order: compiles?", r'''
public static void main(String[] a) {
    try { int x = 1 / 0; }
    catch (Exception e) { System.out.println("E"); }
    catch (ArithmeticException e) { System.out.println("A"); }
}''')

d("E6 multi-catch with related types: compiles?", r'''
public static void main(String[] a) {
    try { int x = 1 / 0; }
    catch (RuntimeException | ArithmeticException e) { System.out.println(e); }
}''')

d("E2 nested try: who catches?", r'''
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
}''')

d("E4 throwing from catch, with a cause", r'''
public static void main(String[] args) {
    try {
        try { throw new IllegalStateException("A"); }
        catch (IllegalStateException e) { throw new RuntimeException("B", e); }
        finally { System.out.println("F"); }
    } catch (RuntimeException e) {
        System.out.println(e.getMessage() + " " + e.getCause().getMessage());
        System.out.println(e.getCause());
    }
}''')

d("E4 two ways to attach a cause", r'''
public static void main(String[] args) {
    RuntimeException r = new RuntimeException("top", new ArithmeticException("root"));
    System.out.println(r);
    System.out.println(r.getCause());
    Exception e2 = new Exception("x");
    e2.initCause(new NullPointerException());
    System.out.println(e2.getCause());
    System.out.println(new Exception("y").getCause());
}''')

d("E2 rethrow + finally (his L08 class A)", r'''
static void m() {
    try { throw new ArithmeticException("AR"); }
    catch (ArithmeticException e) { System.out.println("CT"); throw e; }
    finally { System.out.println("F"); }
}
public static void main(String[] args) {
    try { m(); } catch (Exception e) { System.out.println("main got " + e.getMessage()); }
    System.out.println("end");
}''')

d("E2 System.exit vs finally (his L08)", r'''
public static void main(String[] args) {
    try { System.out.println("T"); System.exit(0); }
    finally { System.out.println("F"); }
}''')

d("E2 uncaught: does finally run? does 'never' print?", r'''
public static void main(String[] args) {
    try { System.out.println("t"); int[] x = new int[1]; x[3] = 0; }
    finally { System.out.println("f"); }
    System.out.println("never");
}''')

d("E5 try-with-resources order", r'''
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
}''')

d("E7 overriding + throws: compiles?", r'''
static class P { void m() {} }
static class C extends P { void m() throws Exception {} }
public static void main(String[] a) {}''')

d("E1 which catch runs? (order matters)", r'''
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
}''')

d("I1 two defaults clash: how to resolve", r'''
interface X { default String hi() { return "X"; } }
interface Y { default String hi() { return "Y"; } }
static class Z implements X, Y {
    public String hi() { return X.super.hi() + Y.super.hi(); }
}
public static void main(String[] a) { System.out.println(new Z().hi()); }''')

d("I1 static interface method via object: compiles?", r'''
interface S { static int k() { return 1; } }
static class T implements S {}
public static void main(String[] a) { System.out.println(new T().k()); }''')

d("I1 forgot public: compiles?", r'''
interface G { int f(); }
static class H implements G { int f() { return 1; } }
public static void main(String[] a) { System.out.println(new H().f()); }''')

d("I4 interface constant vs class field", r'''
interface K { int N = 10; }
static class M implements K { int N = 20; int get() { return N + K.N; } }
public static void main(String[] a) {
    K k = new M();
    System.out.println(K.N + " " + ((M) k).N + " " + new M().get());
}''')

d("I2 lambda + default method returning a lambda", r'''
interface Op {
    int ap(int a, int b);
    default Op twice() { return (a, b) -> 2 * ap(a, b); }
}
public static void main(String[] args) {
    Op add = (a, b) -> a + b;
    System.out.println(add.ap(2, 3) + " " + add.twice().ap(2, 3) + " " + add.twice().twice().ap(1, 1));
}''')

d("I3 Comparable with a tie-breaker", r'''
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
}''')

d("N1 equals OVERLOAD instead of override", r'''
static class B {
    int x; B(int x) { this.x = x; }
    public boolean equals(B o) { return o.x == x; }
}
public static void main(String[] args) {
    B b = new B(1); Object o = new B(1);
    System.out.println(b.equals(new B(1)) + " " + o.equals(new B(1)) + " " + b.equals(o));
}''')

d("N2 anonymous class captures outer state", r'''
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
}''')

d("S1 String is immutable, StringBuilder is not", r'''
public static void main(String[] args) {
    String s = "ab"; s.concat("c"); s.toUpperCase();
    StringBuilder sb = new StringBuilder("ab"); sb.append("c").reverse();
    String t = "a" + "b";
    System.out.println(s + " " + sb + " " + (s == t) + " " + (s == new String("ab")) + " " + s.equals(new String("ab")));
}''')

d("T1 start() vs run()", r'''
public static void main(String[] args) throws InterruptedException {
    Thread t = new Thread(() -> System.out.println(Thread.currentThread().getName()), "worker");
    t.run();
    t.start();
    t.join();
}''')

d("T1 join makes it deterministic; thread states", r'''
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
}''')

# ---- added after the 2023-24 demo final (enum E, generic m3, Predicate m1, throw c) ----
d("EN1 enum basics (demo Q3: E.values()[k])", r'''
enum Lv { LOW, MID, HIGH }
public static void main(String[] a) {
    Lv v = Lv.values()[2];
    System.out.println(v + " " + v.ordinal() + " " + Lv.valueOf("MID").ordinal() + " " + Lv.values().length + " " + v.name().toLowerCase());
}''')

d("EN1 enum with a field + constructor", r'''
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
}''')

d("EN1 valueOf with a bad name", r'''
enum Lv { LOW, MID, HIGH }
public static void main(String[] a) {
    System.out.println(Lv.valueOf("TOP"));
}''')

d("G1 bounded generic method (demo Q3: m3)", r'''
static <T extends Number> double sum(T[] a) {
    double s = 0;
    for (T t : a) s += t.doubleValue();
    return s;
}
public static void main(String[] args) {
    Integer[] i = {1, 2, 3};
    Double[] d = {1.5, 2.5};
    System.out.println(sum(i) + " " + sum(d) + " " + (int) sum(i));
}''')

d("G1 int[] is not Integer[]: compiles?", r'''
static <T extends Number> double sum(T[] a) { return 0; }
public static void main(String[] args) {
    System.out.println(sum(new int[]{1, 2}));
}''')

d("G2 generic class + a generic method inside", r'''
static class Box<T> {
    private T v;
    Box(T v) { this.v = v; }
    T get() { return v; }
    <R> Box<R> map(java.util.function.Function<T, R> f) { return new Box<>(f.apply(v)); }
}
public static void main(String[] args) {
    Box<String> b = new Box<>("java");
    System.out.println(b.get().length() + " " + b.map(String::length).get() + " " + b.map(s -> s + "!").get());
}''')

d("F1 Predicate / Function / Supplier / BiFunction (demo Q3: m1().test)", r'''
public static void main(String[] args) {
    java.util.function.Predicate<Integer> even = v -> v % 2 == 0;
    java.util.function.Predicate<Integer> pos = v -> v > 0;
    System.out.println(even.test(4) + " " + even.negate().test(4) + " " + even.and(pos).test(-2) + " " + even.or(pos).test(-3));
    java.util.function.Function<Integer, Integer> sq = x -> x * x;
    java.util.function.Supplier<String> hi = () -> "hi";
    java.util.function.BiFunction<Integer, Integer, Integer> add = (a, b) -> a + b;
    System.out.println(sq.apply(5) + " " + hi.get() + " " + add.apply(2, 3) + " " + sq.andThen(x -> x + 1).apply(3));
}''')

d("V2 your object IS the exception (demo Q3: throw c)", r'''
static class C extends Exception {
    private int w;
    C(int w) { this.w = w; }
    public String toString() { return "Exception: C: " + w; }
}
public static void main(String[] args) {
    C c = new C(7);
    try { throw c; }
    catch (C e) { System.out.println(e + " | " + e.getMessage() + " | " + (e == c)); }
}''')

def run(i, code):
    tmp = tempfile.mkdtemp()
    src = f"public class {i} {{\n{code}\n}}\n"
    open(os.path.join(tmp, f"{i}.java"), "w").write(src)
    c = subprocess.run(["javac", f"{i}.java"], cwd=tmp, capture_output=True, text=True)
    if c.returncode:
        errs, lines, k = [], c.stderr.replace("\r", "").splitlines(), 0
        while k < len(lines):
            if ": error:" in lines[k]:
                errs.append(re.sub(r"X\d\d[$.]", "", re.sub(r"^.*?\.java:\d+: ", "", lines[k]))); k += 1
                while k < len(lines) and "^" not in lines[k]: k += 1   # skip echoed source
                k += 1
                while k < len(lines) and ".java:" not in lines[k] and not re.match(r"\d+ errors?", lines[k]):
                    errs.append("  " + lines[k].strip()); k += 1       # the "why" lines
            else: k += 1
        return "COMPILE ERROR\n" + "\n".join(errs)
    r = subprocess.run(["java", "-cp", tmp, i], capture_output=True, text=True, timeout=10)
    out = r.stdout.replace("\r", "")
    if r.stderr: out += "(then crashes, stderr:) " + r.stderr.replace("\r", "").splitlines()[0] + "\n"
    return re.sub(r"X\d\d[$.]", "", out.rstrip("\n"))  # top-level classes print without the wrapper prefix

md = ["# Drills: predict the output (or the compile error)\n",
      "Rules: **don't run anything.** Write your answer on paper, then open the answer.",
      "Every answer was produced by actually compiling and running the code (`_make_drills.py`).",
      "Every snippet sits inside `public class Xnn { ... }`, which is why nested classes are `static class`. Treat them as normal top-level classes (in the answers, the wrapper prefix `Xnn$` has been removed from class names, so `MyEx` prints the way it would in your own file).",
      "Score: **32+/38 means you're ready.** For each miss, reread the tag's section in `01_TUTORIAL.md`.\n", "---\n"]
for i, tag, code in D:
    ans = run(i, code)
    md += [f"**{i}** [{tag}]", "```java", code, "```",
           "<details><summary>answer</summary>\n", "```", ans, "```", "</details>\n"]
    print(i, "OK" if ans else "EMPTY")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "02_DRILLS.md"), "w", encoding="utf-8").write("\n".join(md))
