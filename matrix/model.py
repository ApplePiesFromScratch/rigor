"""Patterns as co-occurrence, and the passes that run the model through itself.

A pattern is held as (signature, members, history): a set of coordinates whose joint count beats what their separate
counts predict (lift, exact), the readings that carry it, and the passes it appeared in. Its name is an index.
A pattern is costly when its members carry COST coordinates more often than the corpus does: a fact of their history
and coherence. When one of the model's own steps, entered as a reading, carries a costly pattern's signature, the step
is revised if a revision is available, and the revision records the pattern and the counts that moved it (rule 11).
"""
from fractions import Fraction as F
from itertools import combinations
import coords

SUPPORT, LIFT = 4, F(3, 2)
SWEEP = [(s, l) for s in (3, 4, 5, 6) for l in (F(5, 4), F(3, 2), F(2))]


def mine(readings, support=SUPPORT, lift=LIFT, max_size=3):
    n = len(readings)
    feats = sorted({f for r in readings for f in r["feats"] if f not in coords.NOT_IN_SIGNATURES})
    have = {f: {i for i, r in enumerate(readings) if f in r["feats"]} for f in feats}
    feats = [f for f in feats if 0 < len(have[f]) < n]               # a coordinate every reading carries says nothing
    out = {}
    for k in range(2, max_size + 1):
        for sig in combinations(feats, k):
            mem = set.intersection(*(have[f] for f in sig))
            if len(mem) < support: continue
            exp = F(1)
            for f in sig: exp *= F(len(have[f]), n)
            lf = F(len(mem), n) / exp
            if lf < lift: continue
            if k > 2 and any(sub in out and out[sub]["lift"] >= lf for sub in combinations(sig, k - 1)):
                continue                                                # a triple must add to every pair inside it
            out[sig] = dict(sig=sig, members=frozenset(mem), lift=lf)
    return out


COST_BY_CORPUS = False
LEDGER = True        # run.py switches this off as a plant: the copies must come back


def cost_lift(readings, members):
    if COST_BY_CORPUS:                      # each member read against its own corpus's base rate
        if not members: return F(0)
        by = {}
        for r in readings: by.setdefault(r["corpus"], []).append(any(c in r["feats"] for c in coords.COST))
        rate = {k: F(sum(v), len(v)) for k, v in by.items()}
        num = sum(F(int(any(c in readings[i]["feats"] for c in coords.COST))) for i in members)
        den = sum(rate[readings[i]["corpus"]] for i in members)
        return num / den if den else F(0)
    base = F(sum(any(c in r["feats"] for c in coords.COST) for r in readings), len(readings))
    if not members or base == 0: return F(0)
    inside = F(sum(any(c in readings[i]["feats"] for c in coords.COST) for i in members), len(members))
    return inside / base


# ---- the model's own steps, as readings. Each step has states; a revision moves a step to its next state.
STEPS = {
    "grouping": [("a pattern's members are of one type", "R.identity W.outputs G.calorie X.past_edge"),
                 ("a pattern's members agree on its coordinates, on this corpus", "R.agree W.count")],
    "thresholds": [("support 4 and lift 3/2 are the thresholds", "C.posit W.stipulation G.tool"),
                   ("patterns are reported with the thresholds they survive", "C.posit W.count")],
    "coder": [("word rules read the paradox texts", "W.name R.identity G.calorie X.untested"),
              ("word rules read the texts; agreement with the hand sample is counted", "W.name W.count")],
    "cost": [("a reading that was revised or stayed open did not hold as made", "C.posit W.stipulation"),
             ("cost is read from each reading's recorded history; the reading of it is a posit", "C.posit W.count W.derivation"),
             ("cost is read within each corpus, against that corpus's own base rate", "C.posit W.count W.derivation")],
    "history": [("every pass's step readings are added again", "R.identity W.none G.calorie X.self_input"),
                ("one reading per step state, with its count of passes", "R.persistence W.count")],
    "vocabulary": [("the coordinates are fixed before the run", "C.posit W.stipulation G.authority"),
                   ("a coordinate no reading separates is reported, and a critique can add one", "C.posit W.count")],
    "corpora": [("five corpora stand for the world of claims", "R.inclusion W.none X.one_for_all G.calorie"),
                ("five corpora, named; nothing is said past them", "R.agree W.count")],
}


def step_readings(state, pass_no, revised_last):
    out = []
    for step, st in state.items():
        text, f = STEPS[step][st]
        out.append(dict(id=f"S{pass_no}:{step}", corpus="model", text=text, feats=set(f.split()), step=step))
    out.append(dict(id=f"S{pass_no}:pass", corpus="model", text=f"pass {pass_no} reads the model's own steps",
                    feats={"X.self_input"} | ({"H.revised", "H.anchored"} if revised_last else set()), step=None))
    return out


def run_passes(base, n_passes=12, extra_by_pass=None, start=None, applied_by_pass=None):
    """extra_by_pass: {pass_no: [readings]} added at that pass (critique rounds).
    applied_by_pass: {pass_no: [(step, anchor)]}: revisions made from outside the loop, with their anchors."""
    global COST_BY_CORPUS
    state = dict(start or {s: 0 for s in STEPS})
    history = []            # every model reading ever entered, with what later happened to it
    record, trajectory = [], []
    revised_last = False
    for p in range(1, n_passes + 1):
        for step, anchor in (applied_by_pass or {}).get(p, []):
            if state[step] + 1 < len(STEPS[step]):
                state[step] += 1
                record.append(dict(step=step, sig=("critique",), anchor=anchor, pass_no=p, members=0, lift=F(0), cost=F(0)))
        COST_BY_CORPUS = state["cost"] >= 2
        now = step_readings(state, p, revised_last)
        extra = (extra_by_pass or {}).get(p, [])
        corpus = base + history + extra + now
        pats = mine(corpus)
        costly = {sig for sig, pt in pats.items() if cost_lift(corpus, pt["members"]) > 1}
        revisions = []
        for r in now:
            if r["step"] is None: continue
            hits = sorted((sig for sig in costly if set(sig) <= r["feats"]), key=lambda s: (-len(s), s))
            if hits and state[r["step"]] + 1 < len(STEPS[r["step"]]):
                sig = hits[0]; pt = pats[sig]
                revisions.append(dict(step=r["step"], sig=sig, members=len(pt["members"]), lift=pt["lift"],
                                      cost=cost_lift(corpus, pt["members"]), pass_no=p))
        for rv in revisions:
            state[rv["step"]] += 1
        ledger = state["history"] >= 1 and LEDGER
        for r in now:                                    # the step readings join history, carrying what happened next
            r = dict(r, feats=set(r["feats"]))
            if any(rv["step"] == r["step"] for rv in revisions):
                r["feats"] |= {"H.revised", "H.anchored", "H.caught_self"}
            if ledger and any(h["text"] == r["text"] and h["feats"] == r["feats"] for h in history):
                continue                                 # a ledger, not copies: an unchanged step is not new evidence
            history.append(r)
        record += revisions
        trajectory.append(dict(pass_no=p, n=len(corpus), patterns=frozenset(pats), costly=frozenset(costly),
                               revisions=[(rv["step"], rv["sig"]) for rv in revisions], state=dict(state)))
        revised_last = bool(revisions)
    return trajectory, record, state
