# MOCK FINAL 2 · 70 minutes · new timer

Provided (DO NOT MODIFY): `Q1.java Q2.java Q3.java P.java I.java E.java`
**Write in exam style (the real final checks this with reflection): `public class`, `private` fields, `public` methods.**
You write: `A.java`, `B.java`, `C.java`. No `System.out`. Test with `python ../case_tester.py Q1` (also Q2, Q3).

---
## Q1 (10): write class `A` so Q1 works  (init order, his #1 favourite)
Input `4` → output:
```
Ps main As Pi Pc h=0 Ai Ac
Pi Pc h=0 Ai Ac Aw
54 5 50 57
0 4 9
```
Rules: A extends P. Its static block logs `"As "` and its instance block logs `"Ai "` (append to `P.log`).
A has its own `v = 50` and a `w = 7`. `A()` logs `"Ac "`. `A(int w)` first does everything `A()` does,
then sets w and logs `"Aw "`. `hook()` = v + w. `A.sum(...)` adds any number of ints.
**Before coding, explain to yourself why it's `h=0` and not `h=57`.**

## Q2 (15): write class `B` so Q2 works  (inner / static nested / anonymous)
Input `java 3` → output:
```
I am JAVA
I am java
6 1 7
4 (3,4)
I am JAVAJAVA
avaj java 2
```
Rules: B is an I whose id is its string in UPPERCASE. `Counter` is an inner class: `inc(k)` adds to its own count AND to B's total.
`Pair` is a static nested class, prints as `(x,y)`, and `max()` returns the larger value. `twin()` returns an I whose id is id()+id().
`rev()` reverses the string. `count(ch)` counts occurrences.

## Q3 (15): write class `C` so Q3 works  (try-with-resources, causes)
Input `5` → output:
```
open x;open y;work 2;close y;close x;finally;
E: odd | cause=null
5 -1 -1
```
Input `0` → output:
```
open x;open y;close y;close x;catch / by zero;finally;
java.lang.IllegalStateException: even | cause=E: root
0 -1 -1
```
Rules: C is usable in try-with-resources. It logs `open name;` and `close name;` to a static `C.log`.
`work(n)`: n<0 → throw E("neg"); otherwise log `work (10/n);`.
`chain(n)`: even → IllegalStateException("even") whose cause is E("root"); odd → E("odd").
`parse(s)` returns the int value, or -1 when s isn't a number.
