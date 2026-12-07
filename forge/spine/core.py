"""
forge.spine.core — ONE carrier spine for both scales of instrument.

WHAT THIS MERGE FIXES
=====================
atlas and rigor each implemented the same discipline twice, with two
incompatible tier vocabularies:

    rigor : UNPAID < STIPULATED < CONDITIONAL < EMPIRICAL < FORCED
    atlas : the same names, ordered separately, plus FORCED-on-cut

A finding could not cross between them without a silent regrade. That is
a reification hiding in a type conversion: the same evidence changing tier
because it moved instrument. The ladder is defined ONCE here, and both
scales draw from it.

THE LADDER IS DERIVED, NOT DECLARED
-----------------------------------
A tier is not a label chosen by whoever wrote the finding. It is the
coverage ratio of what was discharged against the scope the claim ranges
over:

    ratio 1, scope undeclared  -> FORCED
    ratio 1, scope declared    -> FORCED-on-cut
    0 < ratio < 1              -> EMPIRICAL
    ratio 0, derived           -> CONDITIONAL
    ratio 0, not derived       -> UNPAID

FORCED-on-cut sits BELOW FORCED and above EMPIRICAL: complete enumeration
over a stated finite scope is stronger than sampling and weaker than an
unbounded proof. atlas had this rung; rigor did not; findings crossing
between them were being rounded to whichever neighbour the target used.

WHAT IS PRESERVED FROM EACH
---------------------------
from rigor : Finding with a REQUIRED falsifier; v == 0.5 as its own pile,
             never half-unpaid; composite capped at the instrument's own
             weakest stipulation.
from atlas : Verdict.__bool__ raises; demand() has no defaults; seal/replay
             hash chains; tree_hash.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from fractions import Fraction as F
import hashlib, json, os, pathlib

# ── the ladder, defined once ──────────────────────────────────────────
TIERS = ["FORCED", "FORCED-on-cut", "EMPIRICAL", "CONDITIONAL",
         "STIPULATED", "UNPAID"]
TIER = {name: i for i, name in enumerate(TIERS)}     # 0 strongest


def weakest(*tiers):
    """Weakest link. The composite of a set of claims is its worst rung."""
    flat = [t for t in tiers if t is not None]
    if not flat:
        return "UNPAID"
    for t in flat:
        if t not in TIER:
            raise ValueError(f"unknown tier {t!r}")
    return TIERS[max(TIER[t] for t in flat)]


def tier_from_coverage(discharged, scope, scope_declared, derived=False):
    """The ONLY way a tier is produced. Nothing may assert one."""
    if scope in (None, 0):
        return "CONDITIONAL" if derived else "UNPAID"
    r = F(discharged, scope)
    if r == 1:
        return "FORCED-on-cut" if scope_declared else "FORCED"
    if r > 0:
        return "EMPIRICAL"
    return "CONDITIONAL" if derived else "UNPAID"


# ── errors ────────────────────────────────────────────────────────────
class ReificationError(TypeError):
    """Raised when a verdict is coerced to a boolean. Rigor is an activity,
    not a badge; the moment it compiles to True it does unmetered modus
    ponens through an organisation."""


class RigorDemandError(RuntimeError):
    """Raised when a caller's declared theta is not met."""


class SelfCheckError(RuntimeError):
    """Raised when the instrument's own detectors fail to re-earn their
    meaning against seeded faults. It refuses to price anything."""


# ── one priced observation ────────────────────────────────────────────
@dataclass
class Finding:
    """A single priced observation. Both scales emit these: a plate about a
    whole repo and a detector about one symbol produce the same object."""
    instrument: str        # which plate or detector raised it
    kind: str
    name: str
    load: float            # countable structural cost
    v: float               # paid fraction in [0,1]; 0.5 is UNKNOWN, not half
    falsifier: str         # required. never empty.
    discharged: int = 0
    scope: object = None
    scope_declared: bool = False
    derived: bool = False
    gating: bool = True
    where: str = ""
    tier: str = field(init=False)

    def __post_init__(self):
        if not self.falsifier:
            raise ValueError(f"{self.kind}:{self.name} has no falsifier")
        if not 0.0 <= self.v <= 1.0:
            raise ValueError(f"v out of range: {self.v}")
        self.tier = tier_from_coverage(self.discharged, self.scope,
                                       self.scope_declared, self.derived)

    @property
    def unpaid(self):
        return self.load * (1 - self.v) if self.v < 0.5 else 0.0

    @property
    def unknown(self):
        """v == 0.5 means the artifact cannot tell whether theta demands the
        structure. Its own pile. Never counted as half-unpaid."""
        return self.load if self.v == 0.5 else 0.0


# ── the composed result ───────────────────────────────────────────────
@dataclass
class Verdict:
    unpaid: float
    unknown: float
    density: float
    total_load: float
    composite: str
    findings: list
    riders: list = field(default_factory=list)
    seal_chain: list = field(default_factory=list)

    def __bool__(self):
        raise ReificationError(
            "A verdict is not a boolean. You cannot write `if audit(x):` — "
            "that turns priced evidence into a badge. Read the ledger, or "
            "state your threshold with .demand(max_tier, tolerate_riders).")

    def demand(self, max_tier, tolerate_riders):
        """No defaults. The instrument has no pass bar; the caller declares
        one, and the resulting accept/reject is the CALLER's verdict."""
        if max_tier not in TIER:
            raise ValueError(f"unknown tier {max_tier!r}")
        if TIER[self.composite] > TIER[max_tier]:
            raise RigorDemandError(
                f"composite {self.composite} is weaker than demanded "
                f"{max_tier}")
        if self.riders and not tolerate_riders:
            raise RigorDemandError(
                f"{len(self.riders)} rider(s) present and not tolerated: "
                + "; ".join(self.riders))
        return True

    def ledger(self):
        return [{"instrument": f.instrument, "kind": f.kind, "name": f.name,
                 "tier": f.tier, "load": f.load, "v": f.v,
                 "unpaid": f.unpaid, "unknown": f.unknown,
                 "falsifier": f.falsifier, "where": f.where}
                for f in self.findings]


def compose(findings, total_load, riders=(), instrument_floor="STIPULATED"):
    """Price findings into a Verdict.

    The composite CANNOT outrank the instrument's own weakest stipulation.
    A clean scan is absence of evidence, not proof of minimality — and the
    instrument's tier order, v-values and thresholds are themselves
    stipulated. That cap is why no audit here can mint a FORCED badge.
    """
    findings = list(findings)
    gating = [f for f in findings if f.gating]
    gate_unpaid = sum(f.unpaid for f in gating)
    all_unpaid = round(sum(f.unpaid for f in findings), 2)
    unknown = round(sum(f.unknown for f in findings), 2)
    density = round(1000.0 * gate_unpaid / total_load, 2) if total_load else 0.0
    w = weakest(*(f.tier for f in findings)) if findings else "UNPAID"
    composite = weakest(w, instrument_floor)
    return Verdict(all_unpaid, unknown, density, round(total_load, 2),
                   composite, findings, list(riders))


# ── loaded history: seals and replay ──────────────────────────────────
def seal(body, chain):
    prev = chain[-1]["sha"] if chain else "genesis"
    blob = json.dumps(body, sort_keys=True, default=str) + prev
    entry = {"gen": len(chain) + 1,
             "sha": hashlib.sha256(blob.encode()).hexdigest()[:16],
             "prev": prev}
    chain.append(entry)
    return entry


def replay(chain, bodies):
    """A seal chain is only evidence if it recomputes. Returns True iff
    every link regenerates from its body and predecessor."""
    prev = "genesis"
    for entry, body in zip(chain, bodies):
        blob = json.dumps(body, sort_keys=True, default=str) + prev
        if hashlib.sha256(blob.encode()).hexdigest()[:16] != entry["sha"]:
            return False
        prev = entry["sha"]
    return True


def tree_hash(root, skip=(".git", "__pycache__", ".venv")):
    """Content hash of a source tree. A verdict expires with the bytes it
    was minted against."""
    h = hashlib.sha256()
    for p in sorted(pathlib.Path(root).rglob("*")):
        if any(s in p.parts for s in skip) or not p.is_file():
            continue
        h.update(str(p.relative_to(root)).encode())
        h.update(p.read_bytes())
    return h.hexdigest()[:16]
