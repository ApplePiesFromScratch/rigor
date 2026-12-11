"""Five corpora of readings. Each reading: id, corpus, text, and a set of coordinates from coords.FEATURES.
Paradoxes are coded by word rules over the catalogue's text fields (never its variant label, which is kept apart
to compare against). The other corpora are coded by hand, each reading with the record it comes from."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "paradox"))
import catalogue as PC

R = lambda id, corpus, text, feats: dict(id=id, corpus=corpus, text=text, feats=set(feats.split()))

WORD_RULES = [
    ("C.two_slot", r"two-valued|sharp|true or false|bivalence|a tie|or it is not|is a heap or|exactly equal"),
    ("C.slot_demanded", r"'[^']+'"),
    ("C.axiom", r"axiom|choice supplies|comprehension|every predicate|by definition"),
    ("C.model", r"model|\bagent\b|law of demand|estimate|Fisher|rational|Heckscher|static, eternal|universe"),
    ("X.one_for_all", r"every frame|one time for both|simultaneity is one|reads the same in every|every good|for all|holds for all|covers|all spending|all elasticities|the period"),
    ("X.level_cross", r"group|whole|total|aggregate|economy|all at once|everyone|sum of|population|national|per-unit|members|a household|one worker"),
    ("X.unending", r"infinit|unending|complete|supertask|limit|zero thickness|zero viscosity|eternal|no last|every day"),
    ("X.self_input", r"itself|its own|ranges over|about naming|about membership|refers to|self-|own origin|own target|own manner|own reading|own speaker"),
    ("R.identity", r"one (name|quantity|procedure|proposition|class|population|property)|names one|read as one|labels|counted as one|indistinguish|nothing distinguishes|same ship|'the same"),
    ("R.possession", r"property|possess|carries|carried|apart from|a magnitude|being better|nameability|is a fixed"),
    ("R.persistence", r"persist|across the loop|state held apart|continuity"),
    ("R.cause", r"reads the effect|cause"),
    ("W.name", r"\bnames?\b|'[^']+'|\bword\b|label"),
    ("W.stipulation", r"posited|stipulat|axiom|choice supplies"),
    ("W.outputs", r"agree|same outputs|resembl|similar"),
]


def code_paradox(x):
    text = " ".join(x["rules"] + [x["posit"], x["edge"]])
    f = {name for name, pat in WORD_RULES if re.search(pat, text, re.I)}
    f |= {"C.posit", "X.past_edge", "K.conflict"}
    if "dogma" in x["site"]: f.add("G.authority")
    if re.search(r"'[^']+'", x["posit"]): f.add("G.grammar")
    if x["kind"] == "veridical": f.add("G.calorie")          # a cheap expectation rule met a count
    if x["kind"] == "anomaly": f.add("G.check_fail")         # an observation failed the model
    if x["rkind"] == "open": f.add("K.open")
    elif x["rkind"] not in ("none",): f |= {"H.revised", "H.anchored", "K.settled"}
    return f


def paradoxes():
    out = []
    for x in PC.E:
        if x["dup"] or x["kind"] not in PC.CLASH: continue
        out.append(dict(id="P:" + x["name"], corpus="paradox", text=x["posit"], feats=code_paradox(x),
                        label=x["variant"], name=x["name"]))
    return out


def conflations():   # rigor docs/CONFLATIONS.md, as found (before correction) with their history
    h = " H.revised H.anchored H.caught_self K.settled K.conflict"
    return [
        R("K1", "conflation", "AND as product and as min read as one on two values", "R.identity W.outputs C.narrow X.past_edge G.calorie" + h),
        R("K2", "conflation", "truncated and signed subtraction read as one", "R.identity W.outputs C.narrow X.past_edge G.calorie" + h),
        R("K3", "conflation", "8-bit wrapping and counting addition read as one", "R.identity W.outputs C.narrow X.past_edge G.tool" + h),
        R("K4", "conflation", "rotations commute in the plane, read for space", "R.identity W.outputs C.narrow X.past_edge X.one_for_all" + h),
        R("K5", "conflation", "rate of a product as product of rates, agreeing on still readings", "R.identity W.outputs C.narrow X.past_edge G.calorie" + h),
        R("K6", "conflation", "per group and total comparisons read as one", "R.identity W.outputs X.level_cross" + h),
        R("K7", "conflation", "energy and torque, one unit name", "R.identity W.name X.past_edge" + h),
        R("K8", "conflation", "forward and backward rates: same output read as same method", "R.identity W.outputs C.narrow" + h),
        R("K10", "conflation", "overflow and theta named as one refusal", "R.identity W.name G.tool" + h),
        R("K11a", "conflation", "velocity addition read as plain addition at low speeds", "R.identity W.outputs C.narrow X.past_edge G.calorie" + h),
        R("K11b", "conflation", "float sums in either order read as one", "R.identity W.outputs C.narrow G.tool" + h),
        R("K12", "conflation", "refusing at each division and at the final ratio read as one", "R.identity W.outputs X.past_edge" + h),
        R("T1", "conflation", "Schrödinger's order and the path integral asserted equivalent", "R.identity W.outputs X.past_edge G.authority" + h),
        R("T2", "conflation", "squaring after summing and summing squares read as one", "R.identity W.outputs C.narrow X.past_edge" + h),
        R("L1", "conflation", "a ratio slot given a value (1/0 = 0)", "R.identity W.stipulation C.axiom G.tool" + h),
        R("L2", "conflation", "a normal form read as the thing it labels", "R.identity W.name C.axiom" + h),
        R("L3", "conflation", "an implication made an equation (propext)", "R.identity W.stipulation C.axiom G.authority" + h),
        R("L4", "conflation", "two folder names merged by a case-blind platform", "R.identity W.name G.tool X.one_for_all" + h),
        R("L5", "conflation", "a hash chain read as covering its last line", "R.inclusion W.derivation X.past_edge X.untested" + h),
    ] + [R(f"M{i}", "conflation", t, "R.agree W.count W.derivation K.settled") for i, t in enumerate((
        "readings and dual numbers agree on pairs", "readings through division and the quotient rule agree on 300 graphs",
        "the backward sweep and reverse mode agree on every graph", "two-cut signal and adjoint gradient agree on 5,200 edges",
        "fork weight and Simpson's rule agree through cubic", "closure and classical primality agree on 2 to 59",
        "carried load and state and path functions agree"), 1)]


def errors():   # the author's own (Claude's) errors in this work, from the ledgers, the commit history and the session
    return [
        R("E1", "self", "paper draft: the arithmetic 'coincides with' dual numbers", "R.identity W.outputs G.calorie G.grammar X.past_edge H.revised H.anchored H.caught_outside"),
        R("E2", "self", "the sweep named backpropagation in PL-LEAN comments", "R.identity W.name G.calorie H.standing H.revised H.anchored H.caught_outside"),
        R("E3", "self", "'confirmation, not discovery' in framework", "R.priority W.outputs G.calorie H.standing H.revised H.anchored H.caught_self"),
        R("E4", "self", "'the anchored step is the Polyak step'", "R.identity W.outputs G.calorie H.standing H.revised H.anchored H.caught_self"),
        R("E5", "self", "'they differ in every row', before the (0; 1) check", "R.difference W.stipulation G.calorie H.revised H.anchored H.caught_self"),
        R("E6", "self", "identical starting values in grow", "R.identity W.stipulation C.posit G.tool H.revised H.anchored H.caught_outside"),
        R("E7", "self", "demonstrations with agreement written in as True", "R.agree W.stipulation X.untested G.calorie H.revised H.anchored H.caught_self"),
        R("E8", "self", "the catalogue missed the birthday entry", "R.inclusion W.none G.check_fail H.revised H.anchored H.caught_self"),
        R("E9", "self", "a script named numbers.py shadowed a standard module", "R.identity W.name G.tool G.check_fail H.revised H.anchored H.caught_self"),
        R("E10", "self", "a scorer matched 'CAL stable' inside 'VENT-LOCAL stable'", "R.identity W.name G.calorie G.check_fail H.revised H.anchored H.caught_self"),
        R("E11", "self", "a diagnostic line written before the number it described", "R.inclusion W.none X.untested G.calorie H.revised H.anchored H.caught_self"),
        R("E12", "self", "stage-7 predictions by mean-field arithmetic that ignored coincidences", "C.model X.level_cross R.inclusion W.stipulation G.calorie G.check_fail H.revised H.anchored H.caught_self"),
        R("E13", "self", "K15 and LACE C3 read nothing: no instrument check", "X.untested W.none G.check_fail H.revised H.anchored H.caught_self"),
        R("E14", "self", "F1 mis-specified the mouth's steps", "C.model X.past_edge W.stipulation G.check_fail H.revised H.anchored H.caught_self"),
        R("E15", "self", "'starting state' where James wrote 'starting position of accumulated historic processing'", "R.possession W.none G.grammar H.revised H.anchored H.caught_outside"),
        R("E16", "self", "anchors where James saw seeds", "R.persistence W.none G.grammar H.revised H.anchored H.caught_outside"),
        R("E17", "self", "discrete vectors where James saw a pressure field", "C.narrow C.two_slot W.none G.calorie H.revised H.anchored H.caught_outside"),
        R("E18", "self", "the revenge objection counted 14 across 8, not 12 across 7", "W.count G.calorie H.revised H.anchored H.caught_self"),
        R("E19", "self", "sealed kill lines: 'a pattern is nothing but'", "R.identity W.stipulation G.grammar G.check_fail H.caught_self"),
        R("E20", "self", "a push went through a failing lint: the exit code was masked by tail", "X.untested G.tool G.check_fail H.caught_self"),
        R("E21", "self", "authorship drafts that misplaced who did what", "R.inclusion W.none G.authority H.revised H.anchored H.caught_outside"),
        R("E22", "self", "errata walls in public READMEs", "W.none G.calorie H.revised H.anchored H.caught_outside"),
        R("E23", "self", "my own summary: 'it is the dual numbers'", "R.identity W.outputs G.calorie H.revised H.caught_outside"),
        R("E24", "self", "critique round 2 written before the run it describes; the run contradicts three of its four points", "R.inclusion W.none X.untested G.calorie H.revised H.anchored H.caught_self"),
        R("E25", "self", "the paper gate's layout check, a negated grep under set -e, could not fail", "X.untested W.none G.tool H.revised H.anchored H.caught_self"),
        R("E26", "self", "verdicts behind '&& echo' in the rigor and PL-LEAN gates could not fail", "X.untested W.none G.calorie G.tool H.standing H.revised H.anchored H.caught_self"),
        R("E28", "self", "'every claim behind those lines held when rerun': true here, false on CI, where pl_verify had never run", "R.inclusion W.count X.one_for_all X.past_edge G.calorie H.revised H.anchored H.caught_self G.check_fail"),
        R("E29", "self", "pl_verify's calibration manifest ignored by a pattern for its working output, so never committed; the check passed only in the working copy", "X.one_for_all X.untested W.name G.tool H.standing H.revised H.anchored H.caught_self G.check_fail"),
        R("E27", "self", "a sentence for rigor's planted-fault rule attached to rule 9, chip's number for that rule", "R.identity W.name G.calorie H.revised H.anchored H.caught_self"),
    ]


def language():   # constructions; each coded for what the grammar demands and what it reports
    return [
        R("G1", "language", "it is raining", "C.slot_demanded G.grammar R.cause W.none"),
        R("G2", "language", "the morning star is the evening star", "R.identity W.outputs G.grammar"),
        R("G3", "language", "the table is brown", "R.possession W.outputs G.grammar C.slot_demanded"),
        R("G4", "language", "there is a chair", "C.slot_demanded W.none G.grammar R.persistence"),
        R("G5", "language", "the cup is on the table", "W.outputs G.grammar"),
        R("G6", "language", "the economy grew", "C.slot_demanded R.possession X.level_cross G.grammar W.count"),
        R("G7", "language", "the market decided", "R.cause X.level_cross C.slot_demanded G.grammar W.none"),
        R("G8", "language", "mistakes were made", "W.none G.grammar"),
        R("G9", "language", "the electron has mass", "R.possession W.outputs G.grammar C.slot_demanded"),
        R("G10", "language", "intrinsic charge", "R.possession W.outputs X.one_for_all"),
        R("G11", "language", "the self", "R.identity R.persistence C.slot_demanded G.grammar W.none"),
        R("G12", "language", "my mind", "R.possession C.slot_demanded G.grammar W.none"),
        R("G13", "language", "in the past", "R.persistence C.slot_demanded G.grammar W.none"),
        R("G14", "language", "three waves", "W.count C.narrow G.grammar"),
        R("G15", "language", "it is late", "C.slot_demanded G.grammar W.none"),
        R("G16", "language", "water falls from cloud to ground", "W.outputs G.grammar"),
        R("G17", "language", "pluit (Latin: rains, no subject)", "W.outputs"),
        R("G18", "language", "es alto (Spanish ser: holds of him)", "R.possession G.grammar W.outputs"),
        R("G19", "language", "está cansado (Spanish estar: holds now)", "W.outputs G.grammar"),
        R("G20", "language", "on stol (Russian: he table, no copula)", "W.outputs"),
        R("G21", "language", "is equivalent to", "R.identity W.outputs G.calorie"),
        R("G22", "language", "nothing but", "R.identity W.stipulation G.grammar"),
        R("G23", "language", "what is the is that is is", "X.self_input C.slot_demanded G.grammar"),
        R("G24", "language", "invariant under rotation", "R.agree W.derivation"),
    ]


def all_readings():
    return paradoxes() + conflations() + errors() + language()
