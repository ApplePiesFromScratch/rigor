#!/usr/bin/env python3
"""revise.py OLD NEW [--record PATH]: check that NEW revises the rule OLD without breaching THETA (RIGOR rule 11).

A rule here is a lint module with PLANTS (sentences it must catch), CLEAN (sentences it must pass, if it has them)
and flags_in(text). The revision is read against the old rule on everything the old rule was checked on:
  prior   every old plant is still caught by NEW, or is listed in the record as retired, with its anchor
  during  every new plant is caught; every clean sentence (old and new) still passes
  after   the record holds an entry for NEW (its sha256 prefix) naming what changed
A change with no anchor in the record is a ratio with nothing under it: THETA, and the revision is refused.
  python3 tools/revise.py tools/revisions/idlint_v1.py tools/idlint.py
  python3 tools/revise.py --plant     # a revision that drops an old plant silently must be refused
"""
import hashlib, importlib.util, os, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RECORD = os.path.join(REPO, "tools", "revisions", "RECORD.md")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def check(old_p, new_p, record_p=RECORD, new_mod=None):
    old, new = load(old_p, "old_rule"), (new_mod or load(new_p, "new_rule"))
    record = open(record_p, encoding="utf-8").read() if os.path.exists(record_p) else ""
    out, bad = [], []
    dropped = [s for s in old.PLANTS if not new.flags_in(s)]
    unanchored = [s for s in dropped if f"retired: {s}" not in record]
    out.append(f"prior: {len(old.PLANTS) - len(dropped)} of {len(old.PLANTS)} old plants still caught"
               + (f"; retired with anchors {len(dropped) - len(unanchored)}" if dropped else ""))
    if unanchored: bad.append(f"old plants dropped with no anchor (THETA): {unanchored}")
    missed = [s for s in new.PLANTS if not new.flags_in(s)]
    clean = list(getattr(old, "CLEAN", [])) + [s for s in getattr(new, "CLEAN", []) if s not in getattr(old, "CLEAN", [])]
    wrong = [s for s in clean if new.flags_in(s)]
    out.append(f"during: {len(new.PLANTS) - len(missed)} of {len(new.PLANTS)} new plants caught; "
               f"{len(clean) - len(wrong)} of {len(clean)} clean sentences pass")
    if missed: bad.append(f"new plants missed: {missed}")
    if wrong: bad.append(f"clean sentences now flagged (the mirror error): {wrong}")
    h = sha(new_p)
    has = f"version {h}" in record
    out.append(f"after: record entry for version {h}: {'present' if has else 'MISSING'}")
    if not has: bad.append(f"no record entry for version {h}")
    return out, bad


if __name__ == "__main__":
    if "--plant" in sys.argv:
        new = load(os.path.join(REPO, "tools", "idlint.py"), "planted")
        keep = new.flags_in
        new.flags_in = lambda s, *a, **k: [] if s == new.PLANTS[0] else keep(s, *a, **k)   # silently stop catching one old plant
        _, bad = check(os.path.join(REPO, "tools", "revisions", "idlint_v1.py"), os.path.join(REPO, "tools", "idlint.py"), new_mod=new)
        caught = any("THETA" in b for b in bad)
        print(f"revise plant (an old plant dropped silently): {'refused' if caught else 'NOT REFUSED'}")
        sys.exit(0 if caught else 1)
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) != 2:
        print(__doc__); sys.exit(2)
    out, bad = check(a[0], a[1])
    for l in out: print(l)
    for b in bad: print("REFUSED:", b)
    print(f"revision: {'PASS' if not bad else 'FAIL'}")
    sys.exit(1 if bad else 0)
