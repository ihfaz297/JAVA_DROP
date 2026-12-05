# JAVA LAB FINAL: 6 Dec 2026 · 70 min · Q1=10, Q2=15, Q3=15

## ⚡ NEW (5 Dec): sir shared last year's REAL final → `demo2324/`. Do it FIRST. Read `01_TUTORIAL.md` Part E.
What it showed (it replaces my earlier guesses where they differ):
- Provided files were **`D.java` (parent class), `E.java` (an ENUM), `I.java` (interface)**, plus `Q1-3.java` drivers that use `IO.println`/`IO.readln`.
- Every driver starts with a **reflection gate**: `public class`, `private` fields, `public` methods, "must be generic".
  **A wrong modifier = 0/10 for that question, even if your logic is perfect.**
- Each question is **small**: formulas found from 10 sample I/Os, 1–3 lines per method.
  The concepts: static vs instance, `String.replace`/`toUpperCase`, `extends D` with a **private** parent field (use `super.m1()`),
  `implements I`, an **inner class** (`b.new N()`), your class **extends Exception** with an overridden `toString`,
  a method returning a **`Predicate`**, `E.values()[k]`, and a **generic method** `<T extends Number> double m3(T[] a)`.
- **Default habit:** `public class X`, all fields `private`, all methods and constructors `public`, inner classes `public`, `@Override` on overrides.

## What the exam is
He gives you `Q1.java Q2.java Q3.java` (each has `main`, reads input, prints everything) and some helper files (last year: `D`, `E`, `I`).
**You write `A.java B.java C.java`. No printing in your files.** Your classes only **return values, store state, or throw**.
`case_tester` runs 10 inputs. Output must match exactly. **Every test passed earns marks.**

| Topic family | Where it showed up | Covered in |
|---|---|---|
| classes, static vs instance, strings, formulas from samples | demo Q1 | tutorial Part E, S1 |
| inheritance (private parent field), interface, inner class | demo Q2, 2021 Q1 | Part E, I1, N2; lab2-prep |
| exceptions, custom toString, Predicate, enum, generics | demo Q3, 2021 Q3 | Part E/F, E1–E7 |
| init order, field hiding, try-with-resources, nested/anonymous classes | 2021 final, his labs | mocks 1 & 2 (harder than the real thing) |

---
## 1. Plan
Files: `demo2324/` (the real 2023-24 final) · `01_TUTORIAL.md` (learn) · `02_DRILLS.md` (38 drills, real javac answers) · `mock1/`, `mock2/` (harder, timed).

**Today, 5 Dec**
| When | What |
|---|---|
| first | **`demo2324/`, timed (70 min)**, using the exam protocol (section 5). Then `01_TUTORIAL.md` Part E to compare. |
| next | `01_TUTORIAL.md` Part F + drills **X31–X38** (enum, generics, Predicate). |
| next | If you haven't yet: tutorial Parts A–C + drills X01–X30. |
| afternoon | **Mock 1**, timed. Write it in exam style: public class, private fields, public methods. Review `_sol/`. |
| evening | **Redo the demo from blank files in under 25 min.** Then Mock 2 if you still have energy. |
| night | Sleep. Being tired on exam day costs more marks than an extra hour of study gains. |

**6 Dec (exam morning):** reread only section 2 and section 5. Arrive 15 minutes early with your **admit card**.

---
## 2. The traps (where marks are lost)
**Trap 0, the reflection gate (from the real 2023-24 final): it zeroes a whole question at once**
- Copy every modifier exactly as his checks ask: `public class A`, `private int i;`, `public` methods (constructors too).
- `getDeclaredMethod("m1")` → `m1` must be **written in your class**. Inheriting it isn't enough (you get `NoSuchMethodException`).
- "must be generic" → `public <T extends Number> double m3(T[] a)`, not `m3(Number[] a)`.
- A parent's `private` field isn't visible in your class (`x has private access in D`). Go through the parent's public method (`super.m1()`).
- `.test(...)` → return a `Predicate`. `E.values()[k]` → enum by index. `throw c` → your class `extends Exception`.

**Classes / inheritance (Q1)**
1. `super(...)` / `this(...)` must be the **first line**. `A(n,k){ this(n+k); }` is counted as **one** object, not two.
2. **Fields are chosen by the declared type, methods by the actual object.** `P p = new A(); p.id` uses P's id, but `p.tag()` calls A's tag.
3. If A declares its own `int id`, then inside A `id` means A's and `super.id` means P's.
4. **Init order:** static blocks (parent first, once) → on each `new`: parent init blocks and field initialisers → parent constructor → child field initialisers and init blocks → child constructor body.
5. If the parent constructor calls an overridden method, the child's fields are **still 0/null** (`h=0` in Mock 2).
6. A static counter in the child counts only child objects. A static counter in the parent counts all objects.
7. Overriding cannot reduce visibility. If the parent method is `public`, yours must also be `public`.
8. A method that returns `new A(...)` (like `next()`) triggers the constructor again, so the counters go up.

**Interfaces / nested (Q2)**
9. **Interface methods are implicitly `public`.** You must write `public` on your implementation, or you get a compile error and lose all 10 tests.
10. Interface fields are `public static final`, so `BASE` works directly inside the implementing class.
11. A `static` method in an interface is called as `I.m()`. It is **not inherited** (`b.m()` is an error).
12. A nested interface is implemented as `implements I.Shape`. An interface with one abstract method is lambda-able.
13. `equals(Object o)` takes an **Object** parameter. `equals(B o)` is an overload, not an override, and fails silently. Use `o instanceof B && ...`.
14. `compareTo` for descending order is `o.x - x`. You need `implements Comparable<B>` for `Arrays.sort`.
15. Inner class: create it with `b.new Inner()`; it reads outer fields directly. Static nested: `new B.Nested()`. Anonymous: `new I(){ public ... }`. Use `B.this.x` inside.

**Exceptions (Q3)**
16. `extends Exception` is **checked**, so the method needs `throws E`. `extends RuntimeException` is unchecked and needs no `throws`.
17. `finally` **always** runs, even after `return`. A `return` inside `finally` overrides the earlier return (avoid it unless asked).
18. Try-with-resources closes resources **in reverse order, BEFORE catch and finally**. A cause can be set with `new RuntimeException("msg", cause)` or `e.initCause(c)`. Default `toString()` = `fully.qualified.Name: message` (custom classes print without a package: `E: root`).

Quick facts: `1/0` → ArithmeticException `/ by zero` · `Integer.parseInt(null)` → NumberFormatException · `arr[5]` → ArrayIndexOutOfBoundsException · `getMessage()` = message only · `toString()` = class name + ": " + message.

---
## 3. How to read his driver file (do this for 3 minutes before you type)
Go line by line through Q?.java and write down every member it uses on your class:
- `new A(n)`, `new A(n,k)` → constructors you need
- `x.score(k)`, `x.score(k,3)` → overloads. Find the return type from how the result is used (`+ " "`, `%.2f` means double).
- `A.made()` → static method. `b.new Counter()` → inner class. `new B.Pair()` → static nested.
- `catch (E e)` around a call → that method `throws E`. `e instanceof F` → **you must create class F**.
- `I lam = (x,y)->...` → I is functional. `I.Shape s = o` → you implement `I.Shape`.
Only then work out formulas from the sample output (set up equations if he hides them).

**Skeleton first:** write every method with a dummy `return 0;` / `return null;` and **compile immediately**. A compiling file scores partial tests. A file that doesn't compile scores 0.

## 4. Threads (in case it shows up)
`class T extends Thread { public void run(){...} }` → `new T().start()` · `new Thread(runnable, "name").start()` ·
`t.join()` waits (this is the only way output stays deterministic) · use `synchronized` on a shared counter method · `Thread.currentThread().getName()`.

## 5. Exam-room protocol (from his instructions, which disqualify people)
1. Turn on VS Code **File > Auto Save** FIRST. Create `Desktop/ExamWork/<RegNo>/`.
2. `7z x Question.7z` (enter the password blind). Copy Q1-3 and P/E/I **into the RegNo folder**. Don't move the PDF there.
3. Put `// Name: ...  Reg: ...` at the top of every file. File names are case-sensitive.
4. Do the **easiest question first** (usually Q1). Pass partial tests everywhere before perfecting one question.
5. `./case_tester.exe Q1.java` (Windows) or `chmod +x case_tester; ./case_tester Q1.java`.
6. Before time's up: delete `case_tester*` and `*.class`. **Search for `System.out` and `IO.print` and remove any debug prints.** Turn the monitor off and don't shut down.
7. Keep your font small and your phone in your bag (even unused, it means expulsion).

## 6. Practising here
```
cd final-prep/mock1
# write A.java B.java C.java here
python ../case_tester.py Q1      # also Q2, Q3
```
To restart a mock: delete your A/B/C.java. Answers are in `_sol/`.
