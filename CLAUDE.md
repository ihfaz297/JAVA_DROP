# JAVA_DROP

A study workspace for SUST CSE 06132134 (OOP Language Lab, Java), built for the **lab final on 6 Dec 2026, 9am**.
It collects the instructor's past papers, lab code and assignments so his exam style can be studied, and holds
exam-format practice material in `final-prep/`.

## Who uses this and how
- The user is a student preparing under time pressure. Use **plain, concrete language**: say which file to open,
  what to type and what to run. Avoid jargon and internal shorthand like "the loop" or "Part E" unless it's defined right there.
- What works best for them: **teaching inside the code files** (comments next to the blanks, DataCamp style) and
  practice with instant feedback, rather than long theory documents.
- Plan for tiredness and stress: short blocks, real breaks, a clear "skip this if behind" order.

## The exam format (from `LabFinalExam_Instructions.pdf` + last year's real final)
- 70 minutes, 3 questions. The instructor provides `Q1.java Q2.java Q3.java` (with `main`, they read stdin and do all the printing)
  plus helper files (last year: `D.java` parent class, `E.java` **enum**, `I.java` interface).
- The student writes `A.java B.java C.java`. These must contain **no printing** (`System.out` / `IO.println`).
- Each driver starts with a **reflection gate**: `public class`, `private` fields, `public` methods, and sometimes
  "method must be generic". One wrong modifier = 0/10 for that question.
- `case_tester.exe Q1.java` runs 10 stdin cases with exact output matching.
- The lab PCs run **JDK 25** (`IO.println`/`IO.readln` are built in). This machine has **JDK 24**.

## Layout
| Path | What |
|---|---|
| `final-prep/` | **The current prep material.** Start at `final-prep/00_START_HERE.md` |
| `final-prep/guided/` | 9 fill-in-the-blank exercises on last year's final, with the lessons in the comments. Order is in its README |
| `final-prep/demo2324/` | Last year's real final (shared by the instructor) + `IO.java` stand-in + answers in `_sol/` |
| `final-prep/mock1/`, `mock2/` | Exam-format mocks (harder than the real thing), answers in `_sol/` |
| `final-prep/01_TUTORIAL.md`, `02_DRILLS.md` | Concept tutorial; predict-the-output drills |
| `lab2-prep/` | Earlier prep for Lab Test 2 (inheritance, init order, nested classes) |
| `Dread-of-CSE/Java/`, `LabFinalQuestions_2021/`, `LabExamQuestions/` | Past papers and solutions |
| `java-lab-codes-2022-batch/`, `java-lab-codes-2024-batch/` | The instructor's lab code. The 2024 batch is **this semester** |
| `*.py` at the root, `submission_config.json` | The user's lab-submission scripts. **Not study material, don't touch them** |

## Tools in `final-prep/`
- **`case_tester.py`**: a clone of the instructor's tester. Run it from inside an exercise folder:
  `python ../case_tester.py Q1` (`../../case_tester.py` from `guided/*`). Compiles like `javac Q1.java`, runs `tests/Q1/*.in`,
  diffs line by line. It also flags `___` blanks, files with no class yet, prints in student files, and `package` lines.
  Timeouts kill the whole process tree, because `java` on PATH is Oracle's `javapath` launcher stub and the real JVM is its child.
- **`_gen.py <mock>`**: regenerates a mock's `tests/*.out` from its `_sol/`.
- **`_make_drills.py`**: rebuilds `02_DRILLS.md`. Every answer comes from actually compiling and running the code.
  Add new drills at the **end**, because `01_TUTORIAL.md` refers to drills by number (X01…).
- **`_make_guided.py`**: rebuilds `guided/` from `demo2324/` and checks every exercise (untouched → friendly message,
  filled with the answers → 10/10). Re-run it after editing any exercise.

## Gotchas
- **JDK 24 vs 25:** the instructor's code uses `IO.println`/`IO.readln` (Java 25). Folders that contain his drivers ship an
  `IO.java` stand-in (one shared `BufferedReader`, because creating a new reader per call loses the second input line).
  The root `IO.java` has that bug. In student-style code, use `System.out`, `super(...)` first, and classic `main`.
- **VS Code shows hundreds of errors:** the Java extension treats the whole workspace as one project, so the duplicate
  `P/E/I/A/B` classes across folders clash. That's noise. `case_tester.py` is the real check. Opening a single
  exercise folder in its own window gives a clean view.
- Run Python with `-I` when it reads files extracted from downloaded archives. Keep extracted archives in scratch folders.
- Before claiming something works, run it: the tester on `_sol/` (expect 10/10 everywhere) and the generator scripts.
