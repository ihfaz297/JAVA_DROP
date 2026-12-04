# JAVA LAB FINAL: 6 Dec 2026 · 70 min · Q1=10, Q2=15, Q3=15

## What the exam is (from the instructions plus 2021 papers plus this semester's code)
He gives you `Q1.java Q2.java Q3.java` (each has `main`, reads stdin, and prints everything) and `P.java E.java I.java`.
**You write `A.java B.java C.java`. There are no prints in your files.** Your classes only **return values, store state, or throw**.
`case_tester` runs 10 hidden inputs. Output must match exactly. So **every test you pass is worth marks**. Partial credit is real.

| Q | Provided helper | What he's almost certainly testing | Evidence |
|---|---|---|---|
| Q1 (10) | **P** = parent class | extend abstract P, `super(...)`, overriding vs **field hiding**, `this(...)` chaining, static counters, init order | 2021 Q1, L05/L06, Lab Test 2 |
| Q2 (15) | **I** = interface | `public` impl, constants, `default`/`static` methods, nested interface, Comparable/equals/toString, inner/static nested/anonymous classes | 2021 Q2, L07, Assignment 02 |
| Q3 (15) | **E** = exception | custom exception subclass, checked (`throws`) vs unchecked, `finally`, cause chaining, multi-catch, try-with-resources | 2021 Q3, L08 |

Threads (L08 second half) are a low-probability wildcard. If they show up, see section 4.

---
## 1. Plan (you start at 6pm today)
Files, in order: `01_TUTORIAL.md` (learn) → `02_DRILLS.md` (30 predict-the-output drills, real javac answers) → `mock1/` and `mock2/` (full timed exams).

**Tonight, 4 Dec (from 6pm)**
| Time | What |
|---|---|
| 6:00–6:15 | Skim this file (sections 2 and 5). |
| 6:15–7:45 | `01_TUTORIAL.md`: Part A (method), Part B (the real 2021 final, solved), Part C (new concepts). Type out the E3 templates once. |
| 7:45–8:30 | `02_DRILLS.md`, on paper. For each miss, reread its tag in the tutorial. |
| break | eat |
| 9:00–10:10 | **Mock 1**, hard timer, real-exam workflow (section 5). |
| 10:10–10:40 | Compare with `mock1/_sol/`. For each failed test, note the trap number from section 2. Sleep. |

**Tomorrow, 5 Dec**
1. Warm-up (40 min): `lab2-prep/04_DRILLS.md` D01–D18. This is the Q1 material, and you've done it before, so it's a fast refresh.
2. **Mock 2**, timed. Review against `_sol/`.
3. Afternoon: **redo both mocks from blank files** (delete your A/B/C). Target under 40 min each. This is where the 30/40 comes from.
4. Evening: redo only the drills you got wrong. Then sleep. Being tired on exam day costs more marks than an extra hour of study gains.

**6 Dec (exam morning):** reread only section 2 and section 5. Arrive 15 minutes early with your **admit card**.

---
## 2. The 18 traps (where marks are lost)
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
6. Before time's up: delete `case_tester*` and `*.class`. **Run a search for `System.out` and remove any debug prints.** Turn the monitor off and don't shut down.
7. Keep your font small and your phone in your bag (even unused, it means expulsion).

## 6. Practising here
```
cd final-prep/mock1
# write A.java B.java C.java here
python ../case_tester.py Q1      # also Q2, Q3
```
To restart a mock: delete your A/B/C.java. Answers are in `_sol/`.
