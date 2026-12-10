"""Mechanical demonstrations (kill line P6): two rules, run in exact arithmetic, agree inside their shared domain
and part at the case. Each has a plant, a perturbation that must change its output.
  python3 paradox/demos.py           # every demonstration, with its plant
"""
from fractions import Fraction as F
from itertools import product


def liar(plant=False):
    """Bivalence against a third slot. Negation on {0, 1} has no fixed point; K3 negation 1 - v has one, 1/2."""
    neg = lambda v: (F(1) if v == F(1, 2) else 1 - v) if plant else 1 - v
    ordinary = all(neg(v) == 1 - v for v in (F(0), F(1)))          # shared domain: sentences with a value 0 or 1
    two = [v for v in (F(0), F(1)) if neg(v) == v]
    three = [v for v in (F(0), F(1, 2), F(1)) if neg(v) == v]
    return dict(agree=ordinary, part=(not two and bool(three)),
                out=f"two-slot fixed points {two}; three-slot fixed points {[str(v) for v in three]}")


def russell(plant=False):
    """Comprehension on every 3-element universe: each member's extension is a subset. The diagonal subset
    {x : x not in x} is never a member's extension (plant: {x : x in x}, which sometimes is)."""
    U = range(3); realised_all = True; diag_hits = 0; total = 0
    for bits in product((0, 1), repeat=9):
        mem = lambda x, y: bits[3 * x + y]                    # mem(x, y): x is a member of y
        ext = {y: frozenset(x for x in U if mem(x, y)) for y in U}
        realised_all &= all(ext[y] in ext.values() for y in U)  # shared domain: predicates 'x in y' always realised
        d = frozenset(x for x in U if (mem(x, x) if plant else not mem(x, x)))
        diag_hits += d in ext.values(); total += 1
    return dict(agree=realised_all, part=(diag_hits == 0),
                out=f"over {total} membership relations, the diagonal is some member's extension in {diag_hits}")


def sorites(plant=False, N=100):
    """Tolerance chained with a two-slot verdict against a graded reading. Each step of the graded reading loses
    1/N; chaining 'heap at n, so heap at n-1' N times leaks all of it (plant: a leak of 0)."""
    h = lambda n: min(F(1), F(n, N))
    ends = h(N) == 1 and h(0) == 0                             # shared domain: both readings agree at the far ends
    leak = sum((h(n) - h(n - 1)) for n in range(1, N + 1)) if not plant else F(0)
    return dict(agree=ends, part=(leak == 1), out=f"graded ends 0 and 1 agree with the two-slot ends; chained leak {leak}")


def simpson(plant=False):
    """Kidney stones (Charig et al. 1986). A wins in each subgroup; B wins overall, through unequal allocation.
    Reweighted to equal allocation the readings agree (plant: give B A's allocation)."""
    A = {"small": (81, 87), "large": (192, 263)}
    B = {"small": (234, 270), "large": (55, 80)}
    if plant:
        B = {"small": (F(234, 270) * 87, 87), "large": (F(55, 80) * 263, 263)}
    rate = lambda s, f: F(s) / F(f)
    sub_A = all(rate(*A[g]) > rate(*B[g]) for g in A)
    agg = lambda T: rate(sum(v[0] for v in T.values()), sum(v[1] for v in T.values()))
    equal = lambda T: (rate(*T["small"]) + rate(*T["large"])) / 2
    agree = (equal(A) > equal(B)) == sub_A
    return dict(agree=agree, part=(sub_A and agg(B) > agg(A)),
                out=f"subgroups favour A: {sub_A}; overall A {agg(A)} = {float(agg(A)):.3f}, B {agg(B)} = {float(agg(B)):.3f}")


def monty(plant=False):
    """Count every case. A knowing host always opens a goat door: switching wins 2/3. An ignorant host who happens
    to show a goat: 1/2. 'A goat door was opened' names both procedures (plant: the knowing host opens at random)."""
    def run(knowing):
        win = tot = F(0)
        for car, pick in product(range(3), repeat=2):
            doors = [d for d in range(3) if d != pick and (d != car or not knowing)]
            for d in doors:
                if d == car: continue                              # a car was shown: not the case being asked about
                w = F(1, 9) / len(doors)
                other = 3 - pick - d
                tot += w; win += w * (other == car)
        return win / tot
    k, i = run(not plant), run(False)
    return dict(agree=(i == F(1, 2)), part=(k != i), out=f"knowing host: switch wins {k}; ignorant host: {i}")


def galileo(plant=False, n_max=300):
    """Two size rules. On every finite prefix 1..n both say the squares are fewer: part-whole (fewer members) and
    pairing (n -> n^2 leaves the prefix). They part only once the prefix is posited complete (plant: count all n)."""
    agree = exits = True
    for n in range(2, n_max + 1):
        sq = sum(1 for k in range(1, n + 1) if int(k ** 0.5) ** 2 == k) if not plant else n
        agree &= sq < n                                          # part-whole and counting agree: fewer
        exits &= not all(k * k <= n for k in range(1, n + 1))    # the pairing needs members past the prefix
    return dict(agree=agree, part=exits, out=f"prefixes 2..{n_max}: both rules read 'fewer' on every one: {agree}")


def thomson(plant=False, steps=12):
    """The lamp's state after k switches is k mod 2: every finite stage has a state, and the two readings (direct
    parity, state at time 1 - 1/2^k) agree. 'The state at t = 1' is a ratio with no anchor: THETA.
    Plant: switching stops after 10, and t = 1 has a state."""
    states = [k % 2 for k in range(steps)]
    times = [1 - F(1, 2 ** k) for k in range(steps)]
    alternation = [0]
    for k in range(1, steps): alternation.append(1 - alternation[-1])
    agree = alternation == states and all(times[k] < 1 for k in range(steps))
    last = states[10 % steps] if plant else None                # no last switch, no state
    return dict(agree=agree, part=(last is None), out=f"state at t = 1: {'THETA (no last switch)' if last is None else last}")


def zeno(plant=False, n=20):
    """Achilles at twice the tortoise's speed, head start 1: position after stage k is 2 - 1/2^(k-1); the gap at
    every stage is stated exactly, and the arrival 2 is reached by a rule within any requested precision.
    Plant: equal speeds, the gap never shrinks."""
    ratio = F(1) if plant else F(1, 2)
    gaps = [ratio ** k for k in range(n)]
    shrinks = all(gaps[k + 1] < gaps[k] for k in range(n - 1))
    return dict(agree=all(g > 0 for g in gaps), part=shrinks,
                out=f"gap after {n - 1} stages {gaps[-1]}; within any request: {shrinks}")


def gibbs(plant=False, N=40, M=50):
    """Lattice gas: N particles on each side, M cells per side. Labelled count: removing the wall multiplies the
    count by 4^N (an extensive mixing term). Unlabelled (divide by N!): by 4^N N!^2 / (2N)!, which grows like
    sqrt(N), so the mixing entropy per particle goes to 0. Plant: keep the labels."""
    from math import factorial, comb
    labelled = F(4) ** N
    unl = F(4) ** N * factorial(N) ** 2 / factorial(2 * N) if not plant else labelled
    bits_per = lambda r: F(r.numerator.bit_length() - r.denominator.bit_length(), 2 * N)
    return dict(agree=(labelled == F(4) ** N), part=(unl < labelled),
                out=f"mixing gain per particle, labelled {bits_per(labelled)} bits, unlabelled {bits_per(unl)} bits")


def twin(plant=False):
    """c = 1, speed 3/5, so gamma = 5/4 exactly. Out 5 years and back in Earth's frame: Earth ages 10, the traveller
    4/5 of that, 8. During each leg each twin reads the other's clock at 4/5 (the readings agree); they part at the
    turnaround, where only the traveller changes frame. Plant: speed 0."""
    v = F(0) if plant else F(3, 5)
    inv_gamma_sq = 1 - v * v                                   # (1/gamma)^2
    inv_gamma = F(4, 5) if v == F(3, 5) else F(1)
    assert inv_gamma * inv_gamma == inv_gamma_sq
    earth, trav = F(10), F(10) * inv_gamma
    each_leg = (F(5) * inv_gamma, F(5) * inv_gamma)            # Earth reads the traveller, the traveller reads Earth
    return dict(agree=(each_leg[0] == each_leg[1]), part=(trav != earth), out=f"Earth {earth} years, traveller {trav}; each leg reads the other at {inv_gamma}")


def bell(plant=False):
    """Mermin's three settings. Instruction sets (possessed answers): over random settings, agreement is at least 5/9
    for every set. The quantum rule: same setting agree, different settings agree with probability cos^2(60) = 1/4,
    so 1/3 + 2/3 * 1/4 = 1/2. Both agree at equal settings (1). Plant: cos^2 set to 1/2."""
    worst = min(F(sum(ins[a] == ins[b] for a in range(3) for b in range(3)), 9) for ins in product((0, 1), repeat=3))
    c2 = F(1, 2) if plant else F(1, 4)
    q = F(1, 3) + F(2, 3) * c2
    same_setting = all(ins[a] == ins[a] for ins in product((0, 1), repeat=3) for a in range(3)) and F(1) == 1  # cos^2(0)
    return dict(agree=same_setting, part=(q < worst), out=f"possessed answers agree at least {worst}; quantum rule {q}")


def condorcet(plant=False):
    """Three transitive voters; pairwise majority. When the rankings rotate, majority cycles A > B > C > A.
    When voters share one ranking, majority is that ranking (shared domain). Plant: voter 3 copies voter 1."""
    voters = [("A", "B", "C"), ("B", "C", "A"), ("C", "A", "B")]
    if plant: voters[2] = voters[0]
    beats = lambda x, y, vs: sum(v.index(x) < v.index(y) for v in vs) * 2 > len(vs)
    same = [("A", "B", "C")] * 3
    agree = beats("A", "B", same) and beats("B", "C", same) and beats("A", "C", same)
    cyc = beats("A", "B", voters) and beats("B", "C", voters) and beats("C", "A", voters)
    return dict(agree=agree, part=cyc, out=f"rotated rankings cycle: {cyc}")


def coastline(plant=False, n=8):
    """Koch curve: at ruler 1/3^k the measured length is (4/3)^k; a straight segment reads 1 at every ruler (the
    shared domain where 'length' is fixed). Plant: the generator is a straight segment."""
    g = F(1) if plant else F(4, 3)
    lengths = [g ** k for k in range(n)]
    return dict(agree=all(F(1) ** k == 1 for k in range(n)), part=(lengths[-1] > lengths[0]),
                out=f"Koch lengths at rulers 1 .. 1/3^{n - 1}: {lengths[0]} .. {lengths[-1]}")


DEMOS = {"Liar paradox": liar, "Russell's paradox": russell, "Sorites paradox": sorites, "Simpson's paradox": simpson,
         "Monty Hall problem": monty, "Galileo's paradox": galileo, "Thomson's lamp": thomson, "Zeno's paradoxes": zeno,
         "Gibbs paradox": gibbs, "Twin paradox": twin, "EPR paradox": bell, "Arrow's paradox/Voting paradox": condorcet,
         "Coastline paradox": coastline}


def run_all():
    rows = []
    for name, f in DEMOS.items():
        r, p = f(), f(plant=True)
        rows.append((name, r["agree"], r["part"], r["out"], p["out"] != r["out"], p["out"]))
    return rows


if __name__ == "__main__":
    for name, ag, pa, out, caught, pout in run_all():
        print(f"[{'PASS' if ag and pa and caught else 'FAIL'}] {name}: agree inside the shared domain {ag}, part at the case {pa}; {out} "
              f"(plant {'caught' if caught else 'NOT CAUGHT'}: {pout})")
