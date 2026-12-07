"""gate: Clean must carry no axioms; each plant must carry its named axiom. Row-level plants test the gate."""
import re, sys
rows = {}
for line in open("audit.txt"):
    m = re.match(r"(\S+) (\S+) axioms=\[([^\]]*)\]", line)
    if m: rows[m[2]] = [a for a in m[3].split(",") if a]
CLEAN = ["Clean.zero_add", "Clean.add_comm", "Clean.min3", "Clean.min3_hh", "Clean.at'", "Clean.at'_one", "Clean.small"]
WANT = {"Plants.em": "Classical.choice", "Plants.unpaid": "sorryAx", "Plants.by_simp": "propext",
        "Plants.by_omega": "propext", "Plants.core_assoc": "propext", "Plants.quietly": "Plants.quietly",
        "Plants.min3": "propext", "Plants.min3_hh": "propext", "Plants.getD_one": "propext"}
def gate(r):
    return all(k in r and r[k] == [] for k in CLEAN) and all(v in r.get(k, []) for k, v in WANT.items())
ok = gate(rows)
p1 = dict(rows); p1["Clean.add_comm"] = ["propext"]
p2 = dict(rows); p2["Plants.getD_one"] = []
caught = not gate(p1) and not gate(p2)
for k in CLEAN: print("  clean  %-20s %s" % (k, rows.get(k, "MISSING")))
for k, v in WANT.items(): print("  plant  %-20s %s (want %s)" % (k, rows.get(k, "MISSING"), v))
print("auditor gate:", "PASS" if ok else "FAIL", "| gate plants:", "caught" if caught else "MISSED")
sys.exit(0 if ok and caught else 1)
