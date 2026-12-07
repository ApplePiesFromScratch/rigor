# Design note — one spine, two scales

## Why a single ladder

A plate result describes a whole repo; a detector result describes one symbol.
Both are evidence about the same thing at different resolutions, so both emit
`spine.Finding` and compose on one ladder. Two ladders would mean a finding
changed tier when it changed instrument, which is a value whose scope moved
without being priced.

## Why the tier is derived

```
tier = discharged / scope
```

An instrument that writes its own rung is grading its own homework. The
meta-gate greps both instrument modules for a `tier=` literal and fails the
build on any.

## Why v = 0.5 is its own pile

When an artifact cannot tell whether theta demands a structure, that is not
half-unpaid — it is unknown, and it is counted separately. A dead-symbol
finding sits there because an external caller the module cannot see would
refute it. Folding it into the unpaid total would let ignorance read as debt.

## Why the composite is capped

A composite can never outrank the instrument's own weakest stipulation. The
tier order, the v-values and the thresholds are themselves stipulated, so an
all-`FORCED` scan still composes to `STIPULATED`. The forge cannot mint a badge
stronger than itself.
