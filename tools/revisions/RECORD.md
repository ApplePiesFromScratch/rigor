# Rule revisions (RIGOR rule 11)

Each entry names a revised rule's version (sha256 prefix), what it was revised from, and the anchor for every
change: the case that moved it. A dropped plant is listed as `retired: <sentence>` with its anchor.

## idlint

- version f45207399d7440e2: the first rule (agreeing outputs written as one method). Anchor: James Pugmire's reading of the
  paper's dual-numbers sentence, and the sweep that found the same wording in six repositories.
- version 4ea177a532e48359, revised from f45207399d7440e2. Added: the variants (subsumption, priority, limit, merged class, persistence,
  verdict), each with a plant; a CLEAN list of correct agreement sentences that must pass (the mirror error).
  Changed: quoted strings in code count as claims (anchor: "classical primality coincide on every closure" sat
  inside a Python string and passed v1); the named-method pattern needs "the" (anchor: "are adjoint" in
  logic/modus, a mathematical term). No plant retired.
