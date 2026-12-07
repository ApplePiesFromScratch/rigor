"""tests/run.py: each instrument against a planted fault. An instrument that cannot fail witnesses nothing."""
import json, os, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(ROOT, "tools")
results = []

def run(args, cwd=None):
    p = subprocess.run([sys.executable] + args, cwd=cwd or ROOT, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr

def check(name, ok):
    results.append(ok); print("  %-4s %s" % ("ok" if ok else "FAIL", name))

with tempfile.TemporaryDirectory() as d:
    led = os.path.join(d, "ledger.jsonl")
    f = os.path.join(d, "claims.txt"); open(f, "w").write("K1 the run prints 42\n")
    run([os.path.join(T, "ledger.py"), "add", "claim", "sealed before the run", "--file", f, "--ledger", led])
    run([os.path.join(T, "seal.py"), f, "--ledger", led])
    run([os.path.join(T, "ledger.py"), "add", "result", "the run printed 42", "--ledger", led])
    code, out = run([os.path.join(T, "ledger.py"), "verify", "--ledger", led])
    check("ledger: a clean chain verifies (3 events)", code == 0 and "unbroken" in out)
    anchor = [l for l in out.splitlines() if "last line hash" in l][0]
    original = open(led).read()

    def tamper(k):
        ls = original.splitlines()
        e = json.loads(ls[k]); e["text"] += " (edited)"; ls[k] = json.dumps(e, sort_keys=True)
        open(led, "w").write("\n".join(ls) + "\n")
        return run([os.path.join(T, "ledger.py"), "verify", "--ledger", led])

    code, out = tamper(1)
    check("ledger: plant (a middle event edited) breaks the chain", code != 0 or "unbroken" not in out)
    code, out = tamper(2)
    chain_silent = code == 0 and "unbroken" in out
    anchored = anchor not in out
    check("ledger: an edit to the LAST event passes the chain alone (no later line seals it)", chain_silent)
    check("ledger: the same edit is caught against the anchored last hash", anchored)
    open(led, "w").write(original)

    clean = os.path.join(d, "clean.md"); open(clean, "w").write("A reading is a value and a rate.\n")
    planted = os.path.join(d, "planted.md"); open(planted, "w").write("The organism holds a value.\n")
    c1, _ = run([os.path.join(T, "wordlint.py"), clean]); c2, _ = run([os.path.join(T, "wordlint.py"), planted])
    check("wordlint: clean text passes", c1 == 0)
    check("wordlint: plant (a refused word) is flagged", c2 != 0)

    tree = os.path.join(d, "tree"); os.makedirs(os.path.join(tree, "Desk")); open(os.path.join(tree, "Desk", "a"), "w")
    c1, _ = run([os.path.join(T, "casecheck.py")], cwd=tree)
    os.makedirs(os.path.join(tree, "desk")); open(os.path.join(tree, "desk", "b"), "w")
    c2, _ = run([os.path.join(T, "casecheck.py")], cwd=tree)
    check("casecheck: no clash passes", c1 == 0)
    check("casecheck: plant (Desk/ beside desk/) is flagged", c2 != 0)

print("instruments: %d of %d hold" % (sum(results), len(results)))
sys.exit(0 if all(results) else 1)
