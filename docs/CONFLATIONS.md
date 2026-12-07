_The Lean proofs and bench runs live in PL-LEAN (`PLC/Conflate.lean`, `bench/conflate.py`) and physics (`twoways`);
this page is the catalogue._

# Conflations: agreement on a narrow alphabet read as identity

Each item comes with a proof that the two operations agree on a narrow alphabet, and a witness where they differ on a
wider one. Lean items carry no axioms.

| # | Two operations | They agree on | They differ at | Kind |
|---|---|---|---|---|
| K1 | AND as product / as min | {0, 1} | (½, ½): ¼ vs ½ | alphabet scope |
| K2 | truncated / signed subtraction | every a = b + k (general proof) | 2 − 5 | alphabet scope |
| K3 | 8-bit wrapping / counting + | a + b < 256 (general) | 200 + 100 | alphabet scope |
| K4 | rotation compositions in either order | the plane: they commute exactly (general) | space: entry −20 vs −12 | alphabet scope |
| K5 | "rate of a product = product of rates" / mix | still readings: both 0 (general) | x·x at 3: 1 vs 6 | still alphabet hides it |
| K6 | compare per group / compare totals (Simpson) | — | A wins each group, B wins the total | order of mixing |
| K7 | energy (dot) / torque (cross) | the same unit, kg·m²·s⁻² | r ⟂ F: dot 0, cross 1 | field of description |
| K8 | forward rates / backward rates | the output: `back_fwd` | cost: forward over P pins = P × backward (9702 vs 3234 on 1078 × nodes) | same output, different method |
| K11a | u + v / (u+v)/(1+uv) | exactly only where uv = 0; within 1/k only below a speed a rule finds (1/6, 1/28, 1/126) | 1/10 + 1/10: 1/5 vs 20/101 | precision read as identity |
| K11b | float sums in either order | dyadic values; ratios always | 0.1, 0.2, 0.3 | alphabet scope |

### In implementation

| # | Two things | They agree on | They differ at | Where checked |
|---|---|---|---|---|
| K9 | a pair of counts / the signed count it reads | pairs related by the weigh | without `add_congr` and `mul_congr`, a reading could depend on the pair chosen | PL-LEAN `PLC/Z.lean`, `PLC/Conflate.lean` |
| K10 | overflow / θ | — | leaving the int64 alphabet is a value outside the alphabet; θ is a ratio with no anchor. A tape that prints "theta" for overflow names the wrong refusal | PL-LEAN `bench/tape.c` |

Notes on scope:
- `PL.Ratio` in framework's `carriers/lean/PropagationLogic.lean` handles magnitudes only, so a signed rate and its
  magnitude share one type there.
- FORCED means accepted by the kernel relative to these definitions, not true of the world.

### Candidates not tested here (state/rate readings; STIPULATED, from the standard definitions)

- **Temperature** is defined as a rate, 1/T = ∂S/∂E, and is usually treated as a property a body holds.
- **Pressure** (−∂E/∂V) and **chemical potential** (∂E/∂N) are rates that are read as states.
- **Force** is a rate of momentum and is often read as a cause held by a body.
- **Probability as frequency vs as a reading of amplitudes**: the two agree on outputs where one path reaches each slot,
  as in twoways.


## More

| # | Two things | They agree on | They differ at | Where checked |
|---|---|---|---|---|
| K12 | refuse at each division / refuse only at the final ratio | every graph whose divisors are all anchored | 1/(1/0): the deferred ratio reads 0 where the graph has no value | PL-LEAN `PLC/Div.lean` `hidden_refusal`; C `-DNOCHECK` |
| T1 | Schrödinger's order (state primary) / the path integral's order (configurations primary) | the outputs: the evolved state equals the sum over paths, exactly | the primitives coincide only while no two paths share a boundary slot (n ≤ 2) | physics `twoways` |
| T2 | squaring after summing / summing the squares | slots reached by one path | 20 of 24 slots at n = 12 | physics `twoways` |
| L1 | a ratio slot / a value slot | — | Lean core proves 1/0 = 2/0; Mathlib's `deriv` of a function with no rate is 0, the same reading as standing still | framework `carriers/lean/PropagationLogic.lean` `PL.Junk`; Mathlib source |
| L2 | a normal form / the thing it labels | — | a normaliser that drops coefficients gives two different values one label | PL-LEAN `PLC/Ring.lean` `broken` |
| L3 | an implication / an equation between propositions | — | `mk.inj` is free, `mk.injEq` costs propext | PL-LEAN audit |
| L4 | two folder names that differ only by case | Linux | Windows and macOS merge them (`desk/` into `Desk/`) | `tools/casecheck.py` |
| L5 | an edit anywhere in a hash-chained ledger | edits before the last line | an edit to the last line passes the chain alone; only an anchored last hash catches it | `tests/run.py` |
