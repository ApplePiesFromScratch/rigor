# Paradox study: kill lines, sealed before any entry was classified

**Thesis (James Pugmire).** A paradox shows bias vectors converging until the joint reading leaves the alphabet
that maps them. The paradox is not in what is observed; it is descriptive rules clashing, in the observation, in
the formalism, or in a dogma.

"Not in reality" cannot be checked as stated. Kind 3 in the workbook: nothing measured or calculated could
decide it. The lines below are the checkable part, put so that the catalogue can refute them.

**Population.** `population.txt`: every entry on four outside lists, taken whole, none chosen by us:
the 2006 snapshot of Wikipedia's *List of paradoxes* (79 entries), Wikipedia's *Physical paradox* page (17),
a paradox index built from Wikipedia's economics category (32), and the infinity paradoxes named in Wikipedia's
*Paradoxes of set theory* page and Sergeyev 2022 (5). Duplicates are kept as listed and marked.

**Fields per entry** (vocabulary fixed in `catalogue.py` before classifying):
kind (antinomy, veridical, falsidical, anomaly, effect, unknown), the rules that clash, where they live
(observation, formalism, dogma), the posit each rule carries beyond what was counted or observed, the
convergence variant, the revision that settled or handles it, and confidence (firm, loose).

| Line | Prediction | Killed if |
|---|---|---|
| P1 | Every clash entry (antinomy, veridical, falsidical, anomaly) names at least two descriptive rules, and at least one of them carries a posit beyond what was counted or observed. | any clash entry whose rules are all bare records of observation or count, and which still contradict |
| P2 | No settled entry was settled by changing an observation record. Each settlement revises a rule: restrict its domain, drop a posit, grow the alphabet, or index the reading. | any settled entry whose settlement edits or discards what was observed |
| P3 | At every clash, each rule holds on its own checked domain, and the case sits past the edge of at least one rule's domain. | any clash where the case sits inside the checked domain of every rule |
| P4 | Between 10 and 35 entries of the population are not clashes at all (effect, unknown). | fewer than 10 or more than 35 |
| P5 | At most 20 clash entries are open: the rules are located but no revision is agreed. | more than 20 |
| P6 | Every mechanical demonstration in `demos.py` shows the two rules agreeing inside their shared domain and parting at the case, with a plant that changes its output. | any demonstration where the rules part inside the shared domain, or whose plant changes nothing |

Classifications are our reading of standard accounts, so P1–P5 rest on judgement; `confidence` marks the
entries where that judgement is loose, and the counts are reported with and without them. P6 is mechanical.
