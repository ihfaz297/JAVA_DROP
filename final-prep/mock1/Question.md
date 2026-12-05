# MOCK FINAL 1 · 70 minutes · start a timer NOW

Provided (DO NOT MODIFY): `Q1.java Q2.java Q3.java P.java I.java E.java`
**Write in exam style (the real final checks this with reflection): `public class`, `private` fields, `public` methods.**
You write: `A.java`, `B.java`, `C.java` in this folder. **No `System.out` anywhere in your files.**
Test: `python ../case_tester.py Q1` (also Q2, Q3). Each should print 10/10.

---
## Q1 (10 marks): write class `A` in A.java so Q1 works
Input `3 4` → output:
```
A3:9
11 33
3 30
A7:21
2 2
A5:15
4 4
```
Rules:
- `A` is a concrete child of `P`. `A(int n)` stores n in P's `id`, and A **also has its own** field `id = n*10`.
- `A(int n, int k)` behaves exactly like `A(n+k)`.
- `score(x)` = `2*x + (P's id)`. `score(x, t)` = `score(x) * t`.
- The tag of an A is `"A"` + P's id.
- `A.made()` = how many A objects have been created.
- `next()` returns a new A whose P-id is one more than this one's.

## Q2 (15 marks): write class `B` in B.java so Q2 works
Input `3 4` → output:
```
109
3#4=109
196
Square 9.00
[B[7], B[4], B[3]]
3#4=-1
true false false
```
Rules:
- `B(int side)`. B is an `I`, an `I.Shape`, and is sortable.
- `calc(a,b)` = `a*b + BASE - side`
- Shape name is `"Square"`, area = side².
- Sorting puts the **largest side first**. Printing a B gives `B[side]`.
- Two B's are equal when their sides are equal. Comparing with a non-B gives `false`, with no crash.

## Q3 (15 marks): write class `C` (and anything else Q3 needs) in C.java
Input `7 0 -3` → output:
```
Start
Caught / by zero
E(-3): negative [E]
wrapped <- E(-3): negative
-1 0 2
End
```
Input `9 3 13` → output:
```
Start
3
E(13): unlucky [F]
wrapped <- E(13): unlucky
-1 -1 2
End
```
Rules:
- `C.safeDiv(a,b)` = a/b.
- `C.check(v)`: v<0 → E("negative", v); v==13 → an **F** with code 13 and message "unlucky"; v>100 → E("too big", v); otherwise return v.
- `C.wrap(v)` calls check. If an E occurs, it throws a RuntimeException with message "wrapped" and the E as its cause.
- `C.tricky(v)`: even → 2v, odd → -1 (do it by **throwing and catching**). It must count every call in `C.calls` using `finally`.

> Stuck for over 8 minutes on one Q? Move on. Partial passes still score. Answers are in `_sol/`, but don't open them until your 70 min is up.
