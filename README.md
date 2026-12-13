# rigor: the instruments and the procedure

[![check](https://github.com/ApplePiesFromScratch/rigor/actions/workflows/check.yml/badge.svg)](https://github.com/ApplePiesFromScratch/rigor/actions/workflows/check.yml)

By James Pugmire. Formalised in Lean, Python and C with Claude (Anthropic) as a research peer; see [Authorship](https://github.com/ApplePiesFromScratch/framework/blob/main/AUTHORSHIP.md).

These are the tools, and the rules recorded from past failures, that the other repositories (framework, PL-LEAN, chip,
physics, grow) run on their claims. Each tool is checked here against a fault planted to make it fail, and each rule is
revised only with the case that moved it (`docs/RIGOR.md` rule 11, `tools/revisions/RECORD.md`).

| Path | What | Planted fault it must catch |
|---|---|---|
| `tools/ledger.py` | append-only, hash-chained event ledger (`add`, `verify`, `show`) | an edited middle event; an edited last event against its anchored hash |
| `tools/seal.py` | hash a kill-lines file into the ledger before the run it governs | — (its hash is checked by the ledger test) |
| `tools/wordlint.py` | the refused words: a reading written as a property | a refused word in a file |
| `tools/mutation_probe.py` | a planted fault for every check at once: change one constant at a time and record whether the verdict flips (run on framework's carriers: 84 of 123 flip) | lists, does not judge |
| `tools/idlint.py` | agreeing outputs written as one method, and its variants (RIGOR rule 10) | sixteen planted sentences; eight that must pass |
| `tools/shlint.py` | a check in a `set -e` gate whose failure the gate cannot see (RIGOR rule 3) | five planted lines; eight safe forms that must pass |
| `tools/revise.py` | a rule revised without an anchor for each change (RIGOR rule 11) | a silently dropped plant |
| `tools/casecheck.py` | two paths differing only by case (Windows and macOS merge them) | `Desk/` beside `desk/` |
| `auditor/` | the Lean axiom auditor: `#audit`, `#why`, `#leans`, and `gate.py` | eight real Lean plants (em, sorry, simp, omega, core `Nat.mul_assoc`, an unused axiom, a wildcard over constructors, core `List.getD`), plus two mutated readings |
| `forge/` | plates price a whole repository; detectors price structure inside a file; one Finding ladder | its own meta-gate, including a tampered chain that must fail replay |
| `pl_verify/` | a grader for model math derivations: verdicts tiered, priced and sealed, never a solver; GSM8K calibration | its own build gate |
| `docs/RIGOR.md` | the procedure, Goodhart and normalisation, the Lean auditor | |
| `docs/BRIDGES.md` | the bridge move across fields: two cut systems, one equation, the toll dropped | |
| `docs/IDENTITY_VECTOR.md` | the error's variants, where formal systems install it, the mirror error | |
| `matrix/` | a heuristics matrix read through relations only, run through itself, three critique rounds, the author and language | an inconsistent rename; the history ledger switched off |
| `paradox/` | 132 paradoxes from four outside lists, kill lines sealed first, 13 run in exact arithmetic | three planted bad entries; a plant per demonstration |
| `docs/CONFLATIONS.md` | agreement read as identity: K1–K12, T1–T2, L1–L5, and methods whose outputs agree, M1–M7 | |

**Check:** run `sh check.sh` (Python 3; Lean 4.36 for the auditor). CI runs it on every push.

`ledger.py` is the same file, byte for byte, in every related repository (framework, PL-LEAN, chip, physics).

**Note on the ledger:** the chain catches an edit to any line but the last. To catch an edit to the last line, paste
`verify`'s last hash somewhere you don't control. A pushed commit does this.

## Authorship

The model is James Pugmire's: Propagation Logic (V, G, θ and the operator P/G→Q), the rate calculus with no
independent variable, de-reification, the error mechanics, relational mechanics and the useful pattern, and the
pedagogy. He built the logic and the calculus first, as an independent researcher. The formalisation in Lean, Python
and C was built with Claude (Anthropic) as a research peer: James set the rules, saw where a frame was wrong before
it was computed, and caught the reifications Claude's defaults kept reintroducing; Claude carried the frame into code
and ran the checks. The planted faults, sealed kill lines and audits here are his method for catching those errors. Full statement: [AUTHORSHIP.md](https://github.com/ApplePiesFromScratch/framework/blob/main/AUTHORSHIP.md).

MIT (see LICENSE).
