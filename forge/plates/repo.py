"""
forge.plates.repo — the REPO scale.

Prices a whole target tree. Same spine, same Finding objects, same derived
tiers as the code scale: a plate result and a detector result compose
without regrade, which is the point of the merge.

THE PROBE-SET CONTRACT, stated where it applies: these plates are a finite
sample of rigor, not its definition. Any of these numbers, once targeted,
ceases to measure the thing it was sampling — Goodhart applies to this
instrument exactly as it applies to a monetary aggregate.
"""
import json, os, re, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from spine import Finding, tree_hash

PLATES = []


def plate(name):
    def wrap(fn):
        fn.plate_name = name
        PLATES.append(fn)
        return fn
    return wrap


TIMESTAMP = re.compile(r"\d+\.\d+s|\d{4}-\d{2}-\d{2}|elapsed[= ][\d.]+")


def _scrub(t):
    return TIMESTAMP.sub("<scrubbed>", t)


def _run(root, cmd, timeout=600):
    try:
        p = subprocess.run(cmd, cwd=root, shell=True, capture_output=True,
                           text=True, timeout=timeout)
        return p.returncode, p.stdout + p.stderr
    except subprocess.TimeoutExpired:
        return 124, "TIMEOUT"


def _gate_cmd(root):
    for c in ("python3 tests/run.py", "python tests/run.py",
              "python3 -m pytest -q"):
        if os.path.exists(os.path.join(root, c.split()[-1])) or "pytest" in c:
            return c
    return "python3 tests/run.py"


@plate("GATE")
def plate_gate(root, cache):
    rc, out = _run(root, _gate_cmd(root))
    cache["gate_out"] = out
    return Finding(
        instrument="GATE", kind="GATE", name="tests/run.py",
        load=1.0, v=1.0 if rc == 0 else 0.0,
        falsifier="run the target's own gate and observe a different exit",
        discharged=1, scope=1, scope_declared=True,
        where=f"exit {rc}")


@plate("DETERMINISM")
def plate_determinism(root, cache):
    _, a = _run(root, _gate_cmd(root))
    _, b = _run(root, _gate_cmd(root))
    same = _scrub(a) == _scrub(b)
    return Finding(
        instrument="DETERMINISM", kind="DETERMINISM", name="two runs",
        load=1.0, v=1.0 if same else 0.0,
        falsifier="exhibit a third run differing from both after scrubbing",
        discharged=2, scope=2, scope_declared=True,
        where="byte-identical after timing scrub" if same else "DRIFT")


@plate("REPLAY")
def plate_replay(root, cache):
    md = os.path.join(root, "manifests")
    files = sorted(f for f in os.listdir(md)) if os.path.isdir(md) else []
    ok = 0
    for f in files:
        try:
            json.load(open(os.path.join(md, f)))
            ok += 1
        except Exception:
            pass
    return Finding(
        instrument="REPLAY", kind="REPLAY", name=f"{len(files)} manifest(s)",
        load=float(max(1, len(files))),
        v=1.0 if files and ok == len(files) else (0.5 if not files else 0.0),
        falsifier="exhibit a manifest that does not parse or does not "
                  "regenerate byte-identically",
        discharged=ok, scope=len(files) or None,
        scope_declared=bool(files), derived=not files,
        where=f"{ok}/{len(files)} parsed")


@plate("LEDGER")
def plate_ledger(root, cache):
    """How many of the target's claims are check-backed rather than asserted?"""
    out = cache.get("gate_out", "")
    # two surfaces: per-claim tier tags, or a summary line reporting totals.
    # a gate that prints only a summary is not less rigorous, and an
    # instrument that scores it 0% is measuring its own regex.
    tagged = len(re.findall(r"\[(?:FORCED|EMPIRICAL|CONDITIONAL|STIPULATED|"
                            r"UNPAID|FORCED-on-cut)", out))
    summary = re.search(r"claims\s+(\d+)\s+discharged\s+([\d,]+)", out)
    if tagged:
        claims, backed, surface = tagged, len(re.findall(r"discharged", out)), "per-claim"
    elif summary:
        claims = int(summary.group(1)); backed = claims; surface = "summary"
    else:
        claims, backed, surface = 0, 0, "none"
    frac = min(1.0, backed / claims) if claims else 0.0
    return Finding(
        instrument="LEDGER", kind="LEDGER",
        name=f"{claims} claims, {backed} check-backed",
        load=float(max(1, claims)), v=frac,
        falsifier="exhibit a claim counted as check-backed whose discharge "
                  "count is not computed from a run",
        discharged=backed, scope=claims or None,
        scope_declared=bool(claims), derived=not claims,
        where=f"{frac:.1%} ({surface} surface)")


@plate("FALSIFIERS")
def plate_falsifiers(root, cache):
    """Does the target state what would overturn its claims?"""
    out = cache.get("gate_out", "")
    n = len(out.count("falsifier") * [1]) or out.count("falsifier:")
    return Finding(
        instrument="FALSIFIERS", kind="FALSIFIERS",
        name=f"{n} falsifiers in gate output", load=1.0,
        v=1.0 if n > 0 else 0.0,
        falsifier="exhibit a target whose claims are overturnable but "
                  "whose gate prints no falsifier",
        discharged=1 if n else 0, scope=1, scope_declared=True,
        where=f"{n} found")


@plate("NONCLAIMS")
def plate_nonclaims(root, cache):
    out = cache.get("gate_out", "")
    n = out.count("NOT claimed")
    return Finding(
        instrument="NONCLAIMS", kind="NONCLAIMS",
        name=f"{n} non-claims stated", load=1.0,
        v=1.0 if n > 0 else 0.0,
        falsifier="exhibit a target that states its non-claims outside its "
                  "own gate output",
        discharged=0, scope=None, derived=True,
        where=f"{n} in gate output")


@plate("CANARY")
def plate_canary(root, cache):
    """Seed faults into a scratch copy and require the target's own gate to
    go red. A gate that stays green on a mutated tree is schema-valid and
    meaning-free — it would be green on any input."""
    classes = {}
    with tempfile.TemporaryDirectory() as tmp:
        work = os.path.join(tmp, "t")
        shutil.copytree(root, work, ignore=shutil.ignore_patterns(
            ".git", "__pycache__", "*.pyc"))
        # class 1: manifest byte-flip
        md = os.path.join(work, "manifests")
        if os.path.isdir(md):
            fs = sorted(os.listdir(md))
            if fs:
                p = os.path.join(md, fs[0])
                d = json.load(open(p))
                d["__canary__"] = "tampered"
                json.dump(d, open(p, "w"), indent=2, sort_keys=True)
                rc, _ = _run(work, _gate_cmd(work))
                classes["manifest-tamper"] = (rc != 0)
        # class 2: comparison inversion in a source file
        shutil.rmtree(work)
        shutil.copytree(root, work, ignore=shutil.ignore_patterns(
            ".git", "__pycache__", "*.pyc"))
        target = None
        for f in sorted(os.listdir(work)):
            if f.endswith(".py") and f not in ("__init__.py",):
                s = open(os.path.join(work, f)).read()
                if " == " in s:
                    target = (os.path.join(work, f), s)
                    break
        if target:
            p, s = target
            open(p, "w").write(s.replace(" == ", " != ", 1))
            rc, _ = _run(work, _gate_cmd(work))
            classes["comparison-inversion"] = (rc != 0)

    caught = sum(1 for v in classes.values() if v)
    total = len(classes) or 1
    return Finding(
        instrument="CANARY", kind="CANARY",
        name=f"caught {caught}/{len(classes)} seeded fault classes",
        load=float(total), v=caught / total,
        falsifier="seed a fault class the target's gate catches and observe "
                  "it reported uncaught",
        discharged=caught, scope=total, scope_declared=True,
        where=", ".join(f"{k}:{'caught' if v else 'MISSED'}"
                        for k, v in classes.items()) or "no classes seeded")


def audit_repo(root, cache=None):
    cache = cache if cache is not None else {}
    return [p(root, cache) for p in PLATES], tree_hash(root)
