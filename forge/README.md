# forge

**One spine, two scales of instrument.** Plates price a whole repo; detectors price structure inside a file. Both emit the same `Finding` and compose on one ladder, so a repo-scale result and a code-scale result never need regrading to sit beside each other.

```
$ python forgectl.py audit ../PL

  FORGE VERDICT — ../PL
  tree d7f950a366ab2304   plates 7   code findings 11
  composite STIPULATED

  REPO SCALE
    [  ok][FORCED-on-cut] GATE         exit 0
    [  ok][FORCED-on-cut] DETERMINISM  byte-identical after timing scrub
    [  ok][FORCED-on-cut] REPLAY       3/3 parsed
    [  ok][FORCED-on-cut] LEDGER       100.0% (summary surface)
    [  ok][FORCED-on-cut] FALSIFIERS   1 found
    [  ok][CONDITIONAL  ] NONCLAIMS    2 in gate output
    [  ok][FORCED-on-cut] CANARY       manifest-tamper:caught, comparison-inversion:caught

  CODE SCALE
    DEAD              10 finding(s)   tier CONDITIONAL
    DEEP_NEST          1 finding(s)   tier FORCED-on-cut

  unpaid 6.0   unknown 35.0   density 6.12/1000
  rider: probe-set contract: these plates are a finite sample of rigor,
         not its definition

  (no --demand given: the forge prices; acceptance is yours to declare)
```

Stdlib only. Python 3.8+.

---

## One ladder

Complete enumeration over a *stated finite scope* is stronger than sampling and
weaker than an unbounded proof, so `FORCED-on-cut` sits between them:

```
FORCED  >  FORCED-on-cut  >  EMPIRICAL  >  CONDITIONAL  >  STIPULATED  >  UNPAID
```

And the rung is **derived, never written**:

```
tier = discharged / scope
  ratio 1, scope undeclared  -> FORCED
  ratio 1, scope declared    -> FORCED-on-cut
  0 < ratio < 1              -> EMPIRICAL
  ratio 0, derived           -> CONDITIONAL
  ratio 0, not derived       -> UNPAID
```

The meta-gate greps both instrument modules for a `tier=` literal and fails
the build if it finds one.

---

## The four clauses, enforced in code

**The Tortoise Clause.** `bool(verdict)` raises `ReificationError`. You cannot
write `if audit(x):` — rigor is an activity, not a value, and the moment it
compiles to a boolean it does unmetered modus ponens through an organisation.
Read the ledger, or state your threshold.

**The Theta Clause.** The instrument has no pass bar. `demand(max_tier,
tolerate_riders)` has no defaults; `audit` exits 0 after printing regardless of
what it found. Only your `--demand` produces an accept/reject — and that is
**your** verdict, not the forge's. Blind spots can be accepted, never silently.

**The POST4 Clause.** A detector that fires on nothing is schema-valid and
meaning-free. Every detector re-earns its meaning against a fixture built for
it — plus a clean fixture that must produce no finding at all — before the forge
prices anything. Neuter a fixture and `SelfCheckError` is raised and nothing is
audited. Outward, the CANARY plate seeds faults into a scratch copy of the
target and requires the target's own gate to go red.

**The Self-Cap.** A composite can never outrank the instrument's own weakest
stipulation. An all-`FORCED` scan still composes to `STIPULATED`, because the
tier order, the v-values and the thresholds are themselves stipulated. **The
forge cannot mint a badge stronger than itself.**

---

## v = 0.5 is its own pile

Preserved from `rigor` and load-bearing. When the artifact cannot tell whether
theta demands a structure, that is not half-unpaid — it is *unknown*, and it is
counted separately. A dead-symbol finding sits at `v=0.5` because an external
caller the module cannot see would refute it. Rolling that into the unpaid
total would let ignorance masquerade as debt.

---

## What it catches

Pointed at a target, the forge reports what the target's own gate cannot see.
Pointed at itself it does the same — the meta-gate verifies its own manifest,
and a byte-flip there fails the build.

Two detector behaviours worth knowing:

- **LEDGER reads two surfaces.** A gate that prints per-claim tier tags and one
  that prints a summary are both legitimate; scoring the second at zero would be
  measuring the regex rather than the target.
- **UNFALSIFIABLE skips forwarding calls.** `Claim(*a, **k)` cannot be judged
  from the call site, because the falsifier may come entirely from the caller.

Canary fixtures are excluded from the code scale. Files that are deliberately
broken are doing their job, and counting them would penalise any repo that
tests its own detectors.


## Usage

```bash
python forgectl.py selfcheck              # detectors re-earn their meaning
python forgectl.py scan   path/to/file.py # code scale
python forgectl.py audit  path/to/repo    # both scales
python forgectl.py audit  path/to/repo --demand FORCED-on-cut --tolerate-riders
python tests/run.py                       # the meta-gate
```

## Layout

```
spine/core.py         the ladder, Finding, Verdict, compose, seal/replay
detectors/structure.py the code scale — five detectors, tiers derived
plates/repo.py         the repo scale — seven plates, tiers derived
fixtures/              one file bad in exactly one dimension, plus a clean one
forgectl.py            the CLI
tests/run.py           the meta-gate: four clauses, live violation attempts
manifests/             the forge's own seal, parity-checked
```

## Non-claims

- **NOT claimed** that a green meta-gate makes the forge correct. It makes the
  forge consistent with its own contract, which is weaker and checkable.
- **NOT claimed** that these plates and detectors define rigor. They are a
  finite, priced sample of it. Any of these numbers, once targeted, ceases to
  measure — Goodhart applies to this instrument exactly as to a monetary
  aggregate.
- **NOT claimed** that a clean scan means an artifact is sound. Absence of
  evidence is not proof of minimality, which is why the self-cap exists.
- **NOT claimed** that the CANARY fault classes are exhaustive. Two are seeded.
  Uncaught classes become named riders rather than silent passes.
