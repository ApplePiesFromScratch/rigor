"""Critique rounds, each written after the previous run was read, coded as readings, and run through the model.
Each point names the reading it criticises and what the model did there. A point that leads to a revision names it."""
R = lambda id, text, feats, revises=None: dict(id=id, corpus="critique", text=text, feats=set(feats.split()), revises=revises)

ROUND1 = [  # written after the first twelve passes
    R("C1.1", "history adds each pass's unchanged step readings again, so copies count as new evidence and the pattern "
              "count rises with no new reading: the persistence error inside the model's own ledger",
      "R.identity W.none G.calorie X.self_input", revises="history"),
    R("C1.2", "cost is read against one base rate for all corpora; settled paradoxes count as revised, so 104 of 124 "
              "patterns come out costly and the word separates almost nothing",
      "R.identity W.stipulation C.posit X.one_for_all", revises="cost"),
    R("C1.3", "the six coordinates and their 39 values were chosen by the author and James; every pattern is a "
              "combination of them, so the pattern list re-reads the vocabulary",
      "C.posit W.stipulation G.authority X.self_input"),
    R("C1.4", "the paradox texts were written with the variant labels in view; 98% coder agreement reads the author "
              "agreeing with himself",
      "R.priority W.outputs X.self_input"),
    R("C1.5", "the language corpus is 24 constructions picked by the author; nothing is said about language past them",
      "R.inclusion W.none X.one_for_all", revises="corpora"),
]

ROUND2 = [  # written after the round-1 rerun: the critique run through the model, and the author run through it
    R("C2.1", "round 1's revisions came from the critique, not from the model's own loop: the loop stops revising "
              "after pass 1, and motion arrives only with readings from outside its rule set",
      "R.agree W.count X.self_input"),
    R("C2.2", "C1.3 says the coordinates are posits, and the model cannot revise them: no step reads its own "
              "vocabulary. The critique names a cut the model has no slot for",
      "C.posit C.narrow X.self_input W.derivation", revises="vocabulary"),
    R("C2.3", "the author's errors carry stock phrasing (G.calorie) in most cases and were caught by James in a "
              "quarter; the critique is written by the same author with the same gradients",
      "G.calorie X.self_input W.count"),
    R("C2.4", "the critique readings themselves light up costly patterns: a critique is a reading like any other and "
              "has no seat outside the matrix",
      "R.agree W.count X.self_input"),
]

ROUND3 = [  # written after the round-2 run was read; round 2 stays as written, as the record
    R("C3.1", "round 2 was written before the round-1 run it describes, and that run contradicts three of its four "
              "points: the loop did revise after pass 1 (history at pass 7, thresholds in round 1); James caught 9 of 23 "
              "errors, not a quarter; 2 of 9 critique readings carry a costly pattern, not all. The same error as E11, "
              "a claim written before the number it describes",
      "R.inclusion W.none X.untested G.calorie"),
    R("C3.2", "M3 is killed: 5 of 28 patterns found on the paradoxes carry lift into another corpus. Most of the "
              "matrix's structure is local to the corpus it was read on, and a claim of general patterns would be used "
              "past its edge",
      "R.agree W.count X.past_edge"),
    R("C3.3", "the gate failed because a prediction died; a gate that fails on an honest kill punishes the record. Gate "
              "the mechanics (renaming, plants) and report the predictions",
      "C.posit W.derivation", revises="thresholds"),
    R("C3.4", "most critique readings carry no costly pattern because they carry the coordinates of corrected claims "
              "(agreement, counts, derivations): a critique reads like the M rows. Its errors show only when a later run "
              "checks it, as this round checked round 2",
      "R.agree W.count W.derivation H.caught_self"),
]
