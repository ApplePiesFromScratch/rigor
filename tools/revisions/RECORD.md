# Rule revisions (RIGOR rule 11)

Each entry names a revised rule's version (sha256 prefix), what it was revised from, and the anchor for every
change: the case that moved it. A dropped plant is listed as `retired: <sentence>` with its anchor.

## RIGOR rule 12

- Added: a claim's reading comes from the procedure it names, and a request for that procedure names no reading and
  owes none. Anchor: in a session of December 2026 this framework's assistant asked the skeptic of a substance claim
  to show the absence, and withdrew it when James Pugmire gave the speaking-without-talking case; an early entry in
  his notes describes the same inversion. The insight was found missing from every repository by a search for it
  on 14 December 2026.

## RIGOR rule 10

- Revised: the general move added (a bridge between incompatible cut systems, the illegal step taken on the far
  side, the side conditions dropped from the statement), described mechanically: the proof's hypotheses against
  the stated result's, and the difference between them. A first draft stated it as a requirement; James Pugmire
  answered "mechanical descriptions not axioms", and it was recast. Anchor: James Pugmire's statement of the move, and `docs/BRIDGES.md`, which
  finds it in about twenty fields, including this framework's own `hidden_refusal`.

## RIGOR rule 3, and shlint

- shlint version 0f62d06b24dce327, a new check under rule 3. Anchor: the paper gate's layout check (`! grep -q Overfull`) passed
  with an overfull box in the log, because `sh` exempts a negated command from `set -e`; the sweep then found the
  same shape in rigor's own gate (forge and pl_verify verdicts behind `&& echo`), in 19 lines of PL-LEAN's gate (the
  bench claims the paper cites, the no-check demo, the ledger behind `|| true`) and in chip's demo benches. Every
  claim behind those lines held when rerun in this workspace; the lines could not have shown a failure. Rule 3
  gained its last sentence.
- The first CI run after the rewrite failed: pl_verify's check had never run on CI, because `sympy` was not installed
  there, and the old `&& echo` line hid the import error behind a green run. The workflow now installs it. The
  claim "held when rerun" was true in this workspace, which has sympy, and not on CI.
- With sympy installed, CI showed pl_verify's committed manifest missing: an ignore pattern for the pipeline's
  working output also matched `manifests/plverify_manifest.json`, so it was never committed (rule 8, the artifact
  people get). The pattern now matches only the working output, and the manifest is committed.

## idlint

- version f45207399d7440e2: the first rule (agreeing outputs written as one method). Anchor: James Pugmire's reading of the
  paper's dual-numbers sentence, and the sweep that found the same wording in six repositories.
- version 4ea177a532e48359, revised from f45207399d7440e2. Added: the variants (subsumption, priority, limit, merged class, persistence,
  verdict), each with a plant; a CLEAN list of correct agreement sentences that must pass (the mirror error).
  Changed: quoted strings in code count as claims (anchor: "classical primality coincide on every closure" sat
  inside a Python string and passed v1); the named-method pattern needs "the" (anchor: "are adjoint" in
  logic/modus, a mathematical term). No plant retired.
- version cab909872427157b, revised from 4ea177a532e48359. Added: the agent variant, intention verbs (demands, knows, believes, prefers, ...)
  given to an abstraction or to one of our own tools, with three plants, and three sentences that must pass (a
  procedure reporting its own run: "the gate refuses a carrier", "running the rule gives"; and a denial of agency).
  Anchor: James Pugmire's instruction not to reify rigor, and the sweep's hits: "the diary's own rigor demands"
  (framework peano), "What the gate demands" (framework lesson 06), "the kernel refuses to pretend otherwise"
  (framework lesson 01). No plant retired.
