"""Maintainer script: regenerate tests/*.out from _sol.  python _gen.py mock1"""
import sys, os, subprocess, tempfile, glob
m = sys.argv[1]; d = os.path.join(os.path.dirname(os.path.abspath(__file__)), m)
out = tempfile.mkdtemp()
srcs = glob.glob(d + "/*.java") + glob.glob(d + "/_sol/*.java")
r = subprocess.run(["javac", "-d", out] + srcs, capture_output=True, text=True)
if r.returncode: print(r.stderr); sys.exit(1)
for q in ("Q1", "Q2", "Q3"):
    for c in sorted(glob.glob(f"{d}/tests/{q}/*.in")):
        res = subprocess.run(["java", "-cp", out, q], input=open(c).read(), capture_output=True, text=True)
        if res.stderr: print(c, res.stderr)
        open(c[:-3] + ".out", "w", newline="\n").write(res.stdout)
print("generated")
