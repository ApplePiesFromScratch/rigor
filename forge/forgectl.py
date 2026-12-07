#!/usr/bin/env python3
"""
forgectl — the merged instrument.

  forgectl audit <path>              price a repo (both scales)
  forgectl scan  <file.py>           price one file (code scale)
  forgectl selfcheck                 re-earn the detectors against fixtures
  forgectl audit <path> --demand TIER [--tolerate-riders]

THE THETA CLAUSE: `audit` prints and exits 0 regardless of what it found.
Only --demand produces an accept/reject, and that verdict is YOURS, not the
instrument's. There is no pass bar in this tool.
"""
import argparse, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from spine import (compose, weakest, RigorDemandError, SelfCheckError,
                   ReificationError, tree_hash)
from detectors import scan, DETECTORS
from plates import audit_repo, PLATES

FIXTURES = os.path.join(HERE, "fixtures")


def selfcheck(verbose=True):
    """THE POST4 CLAUSE. Every detector must catch the fixture built for it
    before the instrument prices anything. A detector that fires on nothing
    is schema-valid and meaning-free."""
    expect = {
        "god_class.py": "GOD_CLASS",
        "deep_nest.py": "DEEP_NEST",
        "bare_except.py": "BARE_EXCEPT",
        "unfalsifiable.py": "UNFALSIFIABLE",
        "dead.py": "DEAD",
    }
    missed, checked = [], 0
    for fname, kind in sorted(expect.items()):
        path = os.path.join(FIXTURES, fname)
        if not os.path.exists(path):
            missed.append(f"{fname}: fixture missing")
            continue
        f, _ = scan(path)
        checked += 1
        if not any(x.kind == kind for x in f):
            missed.append(f"{fname}: {kind} not caught")
        if verbose:
            mark = "ok" if any(x.kind == kind for x in f) else "MISSED"
            print(f"    [{mark:>6}] {kind:<14} <- {fname}")
    # the clean fixture must produce NO gating finding
    clean = os.path.join(FIXTURES, "clean.py")
    if os.path.exists(clean):
        f, _ = scan(clean)
        gating = [x for x in f if x.gating]
        checked += 1
        if gating:
            missed.append(f"clean.py: {len(gating)} false positive(s)")
        if verbose:
            print(f"    [{'ok' if not gating else 'MISSED':>6}] "
                  f"{'NO-FALSE-POSITIVE':<14} <- clean.py")
    if missed:
        raise SelfCheckError("detectors did not re-earn their meaning: "
                             + "; ".join(missed))
    return checked


def cmd_scan(args):
    selfcheck(verbose=False)
    f, total = scan(args.path)
    v = compose(f, total)
    print(f"\n  FORGE SCAN — {args.path}")
    print(f"  load {total:.0f} lines   findings {len(f)}")
    for x in sorted(f, key=lambda y: y.kind):
        print(f"    [{x.tier:<13}] {x.kind:<14} {x.name:<22} "
              f"v={x.v}  load={x.load:.0f}  {x.where}")
        print(f"        falsifier: {x.falsifier}")
    print(f"\n  unpaid {v.unpaid}   unknown {v.unknown}   "
          f"density {v.density}/1000")
    print(f"  composite {v.composite}")
    print("\n  NOT claimed: that these detectors define code health. They are")
    print("  a finite, priced probe of it. Any of these numbers, targeted,")
    print("  ceases to measure.")
    return v


def cmd_audit(args):
    print("\n  SELF-CHECK (detectors re-earn their meaning first)")
    n = selfcheck()
    print(f"  {n} fixtures, all detectors earned\n")

    cache = {}
    pf, th = audit_repo(args.path, cache)

    # code scale across the target's own python files
    cf, cload = [], 0.0
    # A target's canary fixtures are DELIBERATELY defective -- that is their
    # job. Counting them as findings prices the scaffolding, not the work,
    # and would make any repo that tests its own detectors score worse for
    # doing so. Excluded, and the exclusion is named in the output.
    SCAFFOLD = {"fixtures", "testdata", "test_fixtures"}
    excluded = 0
    for dirpath, dirnames, files in os.walk(args.path):
        dirnames[:] = [d for d in dirnames
                       if d not in (".git", "__pycache__", ".venv")]
        if set(os.path.relpath(dirpath, args.path).split(os.sep)) & SCAFFOLD:
            excluded += sum(1 for f in files if f.endswith(".py"))
            dirnames[:] = []
            continue
        for fn in sorted(files):
            if fn.endswith(".py"):
                a, b = scan(os.path.join(dirpath, fn))
                cf.extend(a)
                cload += b

    findings = pf + cf
    riders = [f"{f.instrument}: {f.where}" for f in pf
              if f.v < 1.0 and f.kind in ("CANARY", "REPLAY")]
    if excluded:
        riders.append(f"{excluded} canary fixture file(s) excluded from the "
                      f"code scale: deliberately defective by design")
    riders.append("probe-set contract: these plates are a finite sample of "
                  "rigor, not its definition")
    v = compose(findings, cload + sum(f.load for f in pf), riders)

    print(f"  FORGE VERDICT — {args.path}")
    print(f"  tree {th}   plates {len(pf)}   code findings {len(cf)}")
    print(f"  composite {v.composite}\n")
    print("  REPO SCALE")
    for f in pf:
        mark = "ok" if f.v >= 1.0 else ("~" if f.v == 0.5 else "FAIL")
        print(f"    [{mark:>4}][{f.tier:<13}] {f.instrument:<12} {f.where}")
    if cf:
        print("\n  CODE SCALE")
        kinds = {}
        for f in cf:
            kinds.setdefault(f.kind, []).append(f)
        for k, group in sorted(kinds.items()):
            print(f"    {k:<16} {len(group):>3} finding(s)   "
                  f"tier {weakest(*(g.tier for g in group))}")
    print(f"\n  unpaid {v.unpaid}   unknown {v.unknown}   "
          f"density {v.density}/1000")
    for r in v.riders:
        print(f"  rider: {r}")

    if args.demand:
        try:
            v.demand(args.demand, args.tolerate_riders)
            print(f"\n  YOUR DEMAND MET: composite <= {args.demand}")
            return 0
        except RigorDemandError as e:
            print(f"\n  YOUR DEMAND NOT MET: {e}")
            return 1
    print("\n  (no --demand given: the forge prices; acceptance is yours "
          "to declare)")
    return 0


def main():
    ap = argparse.ArgumentParser(prog="forgectl")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit"); a.add_argument("path")
    a.add_argument("--demand"); a.add_argument("--tolerate-riders",
                                               action="store_true")
    s = sub.add_parser("scan"); s.add_argument("path")
    sub.add_parser("selfcheck")
    args = ap.parse_args()
    if args.cmd == "selfcheck":
        print("\n  FORGE SELF-CHECK")
        try:
            n = selfcheck()
            print(f"\n  {n} fixtures, all detectors re-earned their meaning")
            return 0
        except SelfCheckError as e:
            print(f"\n  SELF-CHECK FAILED: {e}")
            return 1
    if args.cmd == "scan":
        cmd_scan(args); return 0
    return cmd_audit(args)


if __name__ == "__main__":
    sys.exit(main())
