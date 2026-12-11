"""Relational coordinates. A reading is placed only by these; none says what the reading is.
Names are indexes: run.py renames every one of them and checks that nothing else changes (kill line M1)."""

FEATURES = {
    # constraint: the alphabet the reading is stated in
    "C.two_slot": "the verdict alphabet has two slots where the reading is graded",
    "C.slot_demanded": "the grammar or formalism demands a slot be filled (a subject, a referent, a quoted word)",
    "C.posit": "a rule carries something beyond what was counted or observed",
    "C.axiom": "stated by axiom or definition in a formal system",
    "C.model": "a model's rule is used as the rule",
    "C.narrow": "the alphabet the agreement was checked on is narrower than the case",
    # context: where it was checked against where it is used
    "X.past_edge": "used past the domain where it was checked",
    "X.one_for_all": "one context's reading used for every context",
    "X.level_cross": "a reading of parts used for the whole, or the reverse",
    "X.unending": "the end of an unending procedure read as a reading",
    "X.self_input": "the reading takes its own output as input",
    "X.untested": "no check that could fail stands behind it",
    # relation claimed
    "R.identity": "claims two are one",
    "R.inclusion": "claims one covers or contains another",
    "R.priority": "claims one came first, or confirms another",
    "R.persistence": "claims one stays the same across change or time",
    "R.possession": "claims a property held apart from the procedure that reads it",
    "R.cause": "claims an agent or cause behind the reading",
    "R.difference": "claims two differ in kind",
    "R.agree": "claims agreement on named inputs",
    # warrant: what was compared to support it
    "W.outputs": "outputs compared",
    "W.name": "a shared or quoted name",
    "W.stipulation": "stipulated, posited or defined",
    "W.derivation": "the derivations themselves compared, or a proof",
    "W.count": "counted on named cases",
    "W.none": "nothing compared",
    # history
    "H.revised": "later revised",
    "H.anchored": "the revision recorded the case that moved it",
    "H.standing": "stood a long time before it was caught",
    "H.caught_outside": "caught by someone other than its maker",
    "H.caught_self": "caught by its maker or the maker's own checks",
    # gradient: what pushed it into place
    "G.calorie": "reuse of a cheap, stock form",
    "G.grammar": "the language's own slots",
    "G.authority": "doctrine, a textbook or an institution",
    "G.tool": "a tool's or platform's convenience",
    "G.check_fail": "a failed check pushed on it",
    # coherence
    "K.conflict": "conflicts with another reading in the corpus",
    "K.open": "unresolved",
    "K.settled": "resolved",
}
COST = ("H.revised", "K.open", "G.check_fail")      # history and coherence of a reading that did not hold as made
NOT_IN_SIGNATURES = COST + ("H.anchored", "K.settled", "K.conflict")
