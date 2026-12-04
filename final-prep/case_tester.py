"""Clone of sir's case_tester.  Usage (inside a mock folder):  python ../case_tester.py Q1
Compiles Q1.java + whatever it uses (like `javac Q1.java`), runs 10 cases, diffs output exactly."""
import sys, os, subprocess, tempfile, glob, shutil
q = sys.argv[1].replace(".java", "")
here = os.getcwd()
srcs = glob.glob(os.path.join(here, "*.java"))
out = tempfile.mkdtemp()
r = subprocess.run(["javac", "-d", out, "-sourcepath", here, os.path.join(here, q + ".java")],
                   capture_output=True, text=True)  # like `javac Q1.java`: only what Q1 needs
if r.returncode:
    print("COMPILE ERROR\n" + r.stderr); sys.exit(1)
for f in srcs:  # exam rule check
    if os.path.basename(f)[0] in "ABCDF" and "System.out" in open(f, encoding="utf-8", errors="ignore").read():
        print(f"!! {os.path.basename(f)} contains System.out -> ZERO in the real exam")
passed = 0
cases = sorted(glob.glob(os.path.join(here, "tests", q, "*.in")))
for c in cases:
    exp = open(c[:-3] + ".out").read()
    try:
        got = subprocess.run(["java", "-cp", out, q], input=open(c).read(),
                             capture_output=True, text=True, timeout=5)
        got = got.stdout + (("\n[stderr] " + got.stderr) if got.stderr else "")
    except subprocess.TimeoutExpired:
        got = "TIMEOUT"
    name = os.path.basename(c)
    if got.replace("\r", "") == exp.replace("\r", ""):
        passed += 1; print(f"Test {name}: Passed")
    else:
        print(f"Test {name}: FAILED\n  input   : {open(c).read().strip()}\n--- expected ---\n{exp}--- got ---\n{got}")
print(f"\n{passed}/{len(cases)} passed")
shutil.rmtree(out, ignore_errors=True)
