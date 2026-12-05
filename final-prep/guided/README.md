# Guided training: the 2023-24 real final, step by step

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
