"""Clone of sir's case_tester.  Usage (inside mock1/ or mock2/):  python ../case_tester.py Q1
Compiles Q1.java + whatever it uses (like `javac Q1.java`), runs 10 cases, diffs output exactly."""
import sys, os, re, subprocess, tempfile, glob, shutil

if len(sys.argv) < 2:
    sys.exit("usage: python ../case_tester.py Q1     (run it from inside mock1/ or mock2/)")
q = os.path.basename(sys.argv[1]).replace(".java", "").upper()        # Q1, q1, Q1.java all work
here = os.getcwd()
if not os.path.isfile(os.path.join(here, q + ".java")) or not os.path.isdir(os.path.join(here, "tests", q)):
    sys.exit(f"No {q}.java / tests/{q} here ({here}).\n-> cd into final-prep/mock1 (or mock2) first, then: python ../case_tester.py {q}")
if not shutil.which("javac"):
    sys.exit("javac not found on PATH. Open a new terminal, or reinstall the JDK.")

PROVIDED = {"Q1.java", "Q2.java", "Q3.java", "P.java", "D.java", "E.java", "I.java", "IO.java"}

# guided exercises: unfilled ___ blanks -> say exactly where, instead of a confusing compile error
blanks = []
for f in sorted(glob.glob(os.path.join(here, "*.java"))):
    if os.path.basename(f) in PROVIDED: continue
    for n, line in enumerate(open(f, encoding="utf-8", errors="ignore"), 1):
        code_part = line.split("//")[0]
        if "___" in code_part:
            blanks.append(f"   {os.path.basename(f)} line {n}:  {line.strip()}")
for f in sorted(glob.glob(os.path.join(here, "*.java"))):          # from-memory step, nothing written yet
    if os.path.basename(f) in PROVIDED: continue
    body = re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", "", open(f, encoding="utf-8", errors="ignore").read(), flags=re.S))
    if not re.search(r"\b(class|enum|interface)\b", body):
        print(f"{os.path.basename(f)} has no class in it yet. Write it below the comments, save, run again.")
        print("Start with the SKELETON: the class line, fields, and methods that just return 0 / \"\" / null.")
        sys.exit(1)
if blanks:
    print("Fill in every ___ first (" + str(len(blanks)) + " line(s) left):")
    print("\n".join(blanks))
    print("\nReplace each ___ with code, save (Ctrl+S), then run this again.")
    sys.exit(1)
for f in sorted(glob.glob(os.path.join(here, "*.java"))):   # exam rule: no prints in YOUR files
    name = os.path.basename(f)
    if name in PROVIDED: continue
    code = open(f, encoding="utf-8", errors="ignore").read()
    code = re.sub(r"/\*.*?\*/", "", code, flags=re.S)   # block comments (may span lines)
    code = re.sub(r"//[^\n]*", "", code)                  # line comments (to end of LINE only)
    if re.search(r"System\s*\.\s*(out|err)|IO\s*\.\s*print", code):
        print(f"!! {name} has a print statement -> ZERO in the real exam. Remove it before submitting.")
    if re.search(r"^\s*package\s", code, flags=re.M):
        print(f"!! {name} has a `package` line. The exam files are in the default package, so delete it.")

out = tempfile.mkdtemp()
try:
    # -cp <empty dir>: ignore stale .class files lying around; compile only from source
    r = subprocess.run(["javac", "-encoding", "UTF-8", "-d", out, "-cp", out, "-sourcepath", here,
                        os.path.join(here, q + ".java")], capture_output=True, text=True, errors="replace")
    if r.returncode:
        print("COMPILE ERROR  (0 marks until this is fixed: comment out the broken part)\n" + r.stderr)
        sys.exit(1)
    passed, streak, cases = 0, 0, sorted(glob.glob(os.path.join(here, "tests", q, "*.in")))
    for c in cases:
        inp, exp = open(c).read(), open(c[:-3] + ".out").read()
        # files, not pipes: on Windows a pipe-based timeout never fires and the java process spins forever
        with tempfile.TemporaryFile() as fi, tempfile.TemporaryFile() as fo, tempfile.TemporaryFile() as fe:
            fi.write(inp.encode()); fi.seek(0)
            p = subprocess.Popen(["java", "-cp", out, q], stdin=fi, stdout=fo, stderr=fe)
            try:
                p.wait(timeout=4); timed_out = False
            except subprocess.TimeoutExpired:
                # `java` on PATH is often Oracle's javapath launcher stub, which starts the real JVM as a
                # CHILD. p.kill() kills only the stub, so kill the whole tree.
                if os.name == "nt":
                    subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True)
                else:
                    p.kill()
                p.wait(); timed_out = True
            fo.seek(0); fe.seek(0)
            stdout = fo.read().decode("utf-8", "replace"); stderr = fe.read().decode("utf-8", "replace").strip()
        got = stdout + (("[crashed] " + stderr.splitlines()[0] + "\n") if stderr else "")
        if timed_out: got += "TIMEOUT: killed after 4s (infinite loop on this input?)\n"
        streak = streak + 1 if timed_out else 0
        name = os.path.basename(c)
        if got.replace("\r", "") == exp.replace("\r", ""):
            passed += 1; print(f"Test {name}: Passed")
        else:
            print(f"Test {name}: FAILED   input: {inp.strip()}")
            e, g = exp.replace("\r", "").splitlines(), got.replace("\r", "").splitlines()
            for k in range(max(len(e), len(g))):
                el, gl = (e[k] if k < len(e) else "<nothing>"), (g[k] if k < len(g) else "<nothing>")
                print(f"   {'  ' if el == gl else '>>'} line {k+1}: expected [{el}]   got [{gl}]")
            if streak >= 2:
                print("\nStopped early: 2 timeouts in a row means an infinite loop. Fix it, then rerun."); break
    print(f"\n{passed}/{len(cases)} passed")
finally:
    shutil.rmtree(out, ignore_errors=True)
