"""
THE META-GATE.

The forge is an instrument that prices rigor. If it cannot be held to its
own contract it is a badge dispenser with extra steps. Every clause below
is enforced here, in code, against a live attempt to violate it.
"""
import os, subprocess, sys, tempfile, shutil, json

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from spine import (Finding, compose, weakest, tier_from_coverage,
                   ReificationError, RigorDemandError, SelfCheckError,
                   seal, replay, TIERS)
from detectors import scan, DETECTORS
from plates import PLATES
import forgectl

fails = []
def check(name, ok, detail=""):
    print(f"  [{'ok' if ok else 'FAIL':>4}] {name}"
          + (f"   {detail}" if detail else ""))
    if not ok:
        fails.append(name)

print("=" * 70)
print("  FORGE — META-GATE")
print("=" * 70)

# ── CLAUSE 1: THE TORTOISE CLAUSE ────────────────────────────────────
print("\n  TORTOISE CLAUSE — a verdict is not a boolean")
f = Finding(instrument="t", kind="K", name="n", load=1.0, v=1.0,
            falsifier="x", discharged=1, scope=1, scope_declared=True)
v = compose([f], 10)
raised = False
try:
    bool(v)
except ReificationError:
    raised = True
check("bool(verdict) raises ReificationError", raised)
raised = False
try:
    if v:
        pass
except ReificationError:
    raised = True
check("`if verdict:` raises", raised)

# ── CLAUSE 2: THETA CLAUSE ───────────────────────────────────────────
print("\n  THETA CLAUSE — the instrument has no pass bar")
import inspect
sig = inspect.signature(v.demand)
no_defaults = all(p.default is inspect.Parameter.empty
                  for p in sig.parameters.values())
check("demand() has no default arguments", no_defaults, str(sig))
rejected = False
try:
    v.demand("FORCED", tolerate_riders=False)
except RigorDemandError:
    rejected = True
check("demand rejects when composite is weaker than asked", rejected,
      f"composite={v.composite}")

# ── CLAUSE 3: NO ASSERTED TIERS ──────────────────────────────────────
print("\n  DERIVED-TIER CLAUSE — no instrument may write its own rung")
cases = [(10, 10, False, "FORCED"), (10, 10, True, "FORCED-on-cut"),
         (5, 10, True, "EMPIRICAL"), (0, None, False, "UNPAID")]
ok = all(tier_from_coverage(d, s, dec) == exp for d, s, dec, exp in cases)
check("tier is a function of coverage", ok)
srcs = [open(os.path.join(ROOT, p)).read()
        for p in ("detectors/structure.py", "plates/repo.py")]
no_literal = not any('tier="' in s or "tier='" in s for s in srcs)
check("no instrument assigns a tier= literal", no_literal)

# ── CLAUSE 4: POST4 — detectors re-earn meaning ──────────────────────
print("\n  POST4 CLAUSE — detectors re-earn their meaning or nothing is priced")
n = forgectl.selfcheck(verbose=False)
check("all detectors catch their fixture", n >= 6, f"{n} fixtures")

# a detector removed from the set must make selfcheck fail
with tempfile.TemporaryDirectory() as tmp:
    dead = os.path.join(ROOT, "fixtures", "god_class.py")
    bak = os.path.join(tmp, "bak.py")
    shutil.copy(dead, bak)
    open(dead, "w").write("x = 1\n")     # neuter the fixture
    blind = False
    try:
        forgectl.selfcheck(verbose=False)
    except SelfCheckError:
        blind = True
    shutil.copy(bak, dead)
check("a neutered fixture raises SelfCheckError", blind)

# ── SPINE: seal/replay ───────────────────────────────────────────────
print("\n  LOADED HISTORY — seals recompute or they are not evidence")
chain, bodies = [], []
for b in ({"a": 1}, {"b": 2}, {"c": 3}):
    bodies.append(b); seal(b, chain)
check("a well-formed chain replays", replay(chain, bodies))
tampered = list(bodies); tampered[1] = {"b": 99}
check("a tampered chain fails replay", not replay(chain, tampered))

# ── UNIFIED LADDER: the merge invariant ──────────────────────────────
print("\n  MERGE INVARIANT — one ladder, no regrade across scales")
check("FORCED-on-cut sits between FORCED and EMPIRICAL",
      TIERS.index("FORCED") < TIERS.index("FORCED-on-cut") < TIERS.index("EMPIRICAL"))
plate_f = Finding(instrument="GATE", kind="GATE", name="g", load=1.0, v=1.0,
                  falsifier="f", discharged=1, scope=1, scope_declared=True)
code_f = scan(os.path.join(ROOT, "fixtures", "god_class.py"))[0][0]
mixed = compose([plate_f, code_f], 50)
check("a plate finding and a detector finding compose without regrade",
      mixed.composite in TIERS,
      f"{plate_f.tier} + {code_f.tier} -> {mixed.composite}")

# ── FALSIFIER CONTRACT ───────────────────────────────────────────────
print("\n  FALSIFIER CONTRACT — no finding without one")
raised = False
try:
    Finding(instrument="x", kind="K", name="n", load=1.0, v=0.0, falsifier="")
except ValueError:
    raised = True
check("Finding without a falsifier raises at construction", raised)
allf = []
for fn in ("god_class.py", "deep_nest.py", "bare_except.py"):
    allf.extend(scan(os.path.join(ROOT, "fixtures", fn))[0])
check("every emitted finding carries a falsifier",
      all(f.falsifier for f in allf), f"{len(allf)} findings")

# ── SELF-CAP ─────────────────────────────────────────────────────────
print("\n  SELF-CAP — the instrument cannot mint a badge stronger than itself")
perfect = [Finding(instrument="p", kind="K", name=str(i), load=1.0, v=1.0,
                   falsifier="f", discharged=1, scope=1, scope_declared=False)
           for i in range(5)]
pv = compose(perfect, 100)
check("an all-FORCED scan still composes to STIPULATED", pv.composite == "STIPULATED",
      f"findings all {perfect[0].tier} -> {pv.composite}")

# ── MANIFEST PARITY — the blind spot the forge found in itself ───────
# The forge's first self-audit reported manifest-tamper:MISSED: its own
# meta-gate did not verify its own manifest, so a byte-flip there went
# undetected. That is precisely the finding the harness exists to make.
# Fixed here rather than excused, and the fix is itself tamper-checked.
print("\n  MANIFEST PARITY — the forge's own seal must recompute")
mpath = os.path.join(ROOT, "manifests", "forge_manifest.json")
try:
    m = json.load(open(mpath))
except Exception as e:
    m = None
check("forge manifest parses", m is not None)
if m:
    check("ladder in manifest matches the spine", m.get("ladder") == TIERS,
          f"{len(TIERS)} rungs")
    check("plate roster matches", set(m.get("plates", ())) ==
          {p.plate_name for p in PLATES})
    check("detector roster matches", set(m.get("detectors", ())) ==
          {d.det_name for d in DETECTORS})
    check("no canary key present (tamper marker)", "__canary__" not in m)
    check("self-cap recorded", m.get("self_cap") == "STIPULATED")

print("\n" + "=" * 70)
if fails:
    print("  META-GATE FAILED")
    for f in fails:
        print(f"    - {f}")
    sys.exit(1)
print("  NOT claimed: that a green meta-gate makes the forge correct. It")
print("  makes the forge consistent with its own contract, which is a")
print("  weaker and checkable thing.")
print("  NOT claimed: that these plates and detectors define rigor. They")
print("  are a finite sample of it. Any of them, targeted, ceases to measure.")
print("\n  META-GATE PASSED")
sys.exit(0)
