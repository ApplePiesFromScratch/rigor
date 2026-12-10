"""The paradox catalogue: every entry of population.txt, classified with a fixed vocabulary.

Each clash entry names the rules that clash, where they live, the posit beyond what was counted or observed,
the edge (where the case sits past a rule's checked domain), the convergence variant, and the revision that
settled it, or "open". Classifications are our reading of standard accounts; `conf` says how firm that reading is.
"""

KINDS = {
    "antinomy": "accepted rules of reasoning reach a contradiction",
    "veridical": "a counted or proved result clashes with an expectation rule; the count stands",
    "falsidical": "a misstep in the argument produces the clash",
    "anomaly": "a model's rule meets an observation it did not predict",
    "effect": "a named effect or technique; no two rules clash",
    "unknown": "we cannot state the rules from what we know; not classified",
}
CLASH = ("antinomy", "veridical", "falsidical", "anomaly")
SITES = ("observation", "formalism", "dogma")
VARIANTS = {
    "SELF": "a rule applied to its own output, with no anchor outside it",
    "EDGE": "a graded reading forced into a two-slot alphabet",
    "PERSIST": "identity across change or time posited",
    "IDENT": "one name over two procedures, or two things read as one",
    "COMPLETE": "an unending procedure's end posited as reached",
    "LEVEL": "a rule that holds for parts read as holding for the whole, or the reverse",
    "FRAME": "one observer's reading taken as the reading",
    "PROP": "a procedure's output read as a property possessed apart from the procedure",
    "NORMS": "two stipulated rules (attributes, norms, injunctions) that no case can meet together",
    "MODEL": "a model's rule read as the world's rule",
}
RKINDS = {
    "restrict": "a rule's domain is narrowed",
    "drop": "a posit is dropped",
    "grow": "the alphabet gains a slot: a third value, a degree, a mixed strategy",
    "index": "the reading is indexed to its procedure, frame, language or standpoint",
    "count": "the expectation rule yields to counting every case",
    "error": "the misstep in the argument is located",
    "open": "the rules are located; no revision is agreed",
    "none": "not a clash, or not classified",
    "measure-rule": "a rule inside the measuring procedure is revised",
}

E = []


def e(name, kind, rules=(), site="", posit="", edge="", variant="", revision="", rkind="none", conf="firm", dup=None):
    E.append(dict(name=name, kind=kind, rules=list(rules), site=site, posit=posit, edge=edge, variant=variant,
                  revision=revision, rkind=rkind, conf=conf, dup=dup))


def unknown(name):
    e(name, "unknown", conf="loose")


# ---------------------------------------------------------------- W2006: self-referential
e("Berry paradox", "antinomy", ["a phrase of fewer than N words names at most one number",
  "'the least number not nameable in fewer than eleven words' names a number in ten words"], "formalism",
  "nameability is a property a number has, apart from the language doing the naming",
  "the naming rule is applied to a phrase about naming", "SELF",
  "definability is relative to a language and stated in a metalanguage", "index")
unknown("Brian's paradox")
e("Curry's paradox", "antinomy", ["a sentence may say 'if this sentence is true, then Q'",
  "modus ponens with contraction"], "formalism", "unrestricted self-reference together with contraction",
  "the rules are applied to a sentence about itself", "SELF",
  "restrict contraction or self-reference (substructural and typed logics)", "restrict")
e("Epimenides paradox", "falsidical", ["Epimenides, a Cretan, says all Cretans always lie",
  "every statement is true or false"], "formalism", "'liar' read as a property every Cretan has at every utterance",
  "the claim is applied to its own speaker", "SELF",
  "the statement is simply false if any Cretan ever tells the truth; no contradiction", "error")
e("Exception paradox", "antinomy", ["every rule has an exception", "that rule is itself a rule"], "formalism",
  "the rule ranges over all rules, itself included", "the rule is applied to itself", "SELF",
  "restrict its range to rules of another level", "restrict", conf="loose")
e("Grelling-Nelson paradox", "antinomy", ["a word is heterological when it does not describe itself",
  "'heterological' is a word"], "formalism", "describing-itself is a fixed property of a word",
  "the predicate is applied to its own name", "SELF", "separate object language and metalanguage", "index")
e("Hegel's paradox", "antinomy", ["history teaches that nobody learns from history",
  "the sentence is itself a lesson from history"], "formalism", "one learner covers everyone, the speaker included",
  "the lesson is applied to its own teller", "SELF", "index the lesson to who learns it", "index", conf="loose")
e("Liar paradox", "antinomy", ["'this sentence is false'", "every sentence is true or false"], "formalism",
  "bivalence for every grammatical sentence", "the truth rule is applied to its own output", "SELF",
  "a third slot (truth-value gaps, K3, Kripke) or a hierarchy of truth predicates", "grow")
e("Paradoxical combinator (Y combinator)", "veridical", ["any term may be applied to any term, itself included",
  "a logic read through its terms needs every proof to end"], "formalism", "unrestricted self-application",
  "a term applied to itself", "SELF", "types forbid self-application; simply typed lambda calculus has no Y", "restrict")
e("Petronius' paradox", "antinomy", ["moderation in all things", "including moderation"], "formalism",
  "the rule ranges over itself", "the rule is applied to itself", "SELF", "index the rule to the things it governs",
  "index", conf="loose")
e("Quine's paradox", "antinomy", ["'yields falsehood when preceded by its quotation' yields falsehood when preceded by its quotation",
  "every sentence is true or false"], "formalism", "bivalence for every grammatical sentence",
  "self-reference built without an indexical", "SELF", "as the liar: gaps or a hierarchy", "grow")
e("Paradox of the Court", "antinomy", ["the contract: Euathlus pays when he wins his first case",
  "the court's judgement binds"], "formalism", "both rules settle one case that is about the contract itself",
  "the first case is the contract's own trigger", "SELF",
  "index by time: the first judgement comes first; a second suit then settles payment", "index", conf="loose")
e("Russell's paradox", "antinomy", ["every predicate defines a set", "classical logic"], "formalism",
  "a set exists for every predicate, the set of all non-self-membered sets included",
  "comprehension applied to a predicate about membership in the set being defined", "SELF",
  "restrict comprehension (separation in ZF, or types)", "restrict")
e("Richard's paradox", "antinomy", ["numbers definable in English form a list",
  "the diagonal of that list is defined in English"], "formalism", "one language both lists and diagonalises",
  "the definition refers to the list it is on", "SELF", "separate the language from the metalanguage", "index")
unknown("Shaynes Paradox")
e("Don't read this", "antinomy", ["the instruction: do not read this", "the instruction takes effect when read"],
  "formalism", "an instruction governs its own reading", "the rule is applied to its own reading", "SELF",
  "index the instruction's scope to what follows it", "index", conf="loose")
e("Intentionally blank page", "falsidical", ["the page says it is blank", "the page carries that sentence"],
  "formalism", "the sentence is counted among the page's contents", "the description covers itself", "SELF",
  "the notice refers to content other than itself", "index", conf="loose")
unknown("Drasin's Paradox")
e("Ordering a servant not to serve you", "antinomy", ["obey every order", "the order is: do not obey my orders"],
  "dogma", "the order ranges over itself", "obeying it disobeys it", "SELF",
  "index the order's scope to orders other than itself", "index", conf="loose")
# ---------------------------------------------------------------- vagueness
e("Ship of Theseus", "antinomy", ["identity is continuity through gradual replacement",
  "identity is sameness of parts"], "formalism", "'the same ship' is one property that both rules read",
  "the rules agree until the old planks are reassembled", "PERSIST",
  "index identity to its criterion; no single answer is agreed", "open")
e("Sorites paradox", "antinomy", ["one grain never turns a heap into a non-heap", "a pile is a heap or it is not",
  "one grain is not a heap"], "formalism", "'heap' has a sharp two-valued extension",
  "the tolerance rule is chained past the far end where it was checked", "EDGE",
  "degrees, supervaluation or epistemic boundaries; none is agreed", "open")
# ---------------------------------------------------------------- mathematical and statistical
e("Apportionment paradox", "veridical", ["Hamilton's largest-remainder rule", "a larger house never costs a state a seat"],
  "formalism", "one method can meet every fairness condition", "the Alabama case at 299 against 300 seats", "NORMS",
  "Balinski and Young: no method meets quota and avoids the paradoxes; choose which rule to give up", "restrict")
e("Arrow's paradox/Voting paradox", "veridical", ["each voter's ranking is transitive", "pairwise majority decides"],
  "formalism", "the group's preference is a ranking, like a voter's", "three voters, three options, rotated rankings",
  "LEVEL", "drop the posit: majority preference over three options need not be a ranking", "drop")
e("Benford's law", "veridical", ["leading digits are uniform", "counted leading digits of scale-spanning data follow log10(1 + 1/d)"],
  "observation", "the digit is a property apart from the multiplicative process that produced the number",
  "data spanning several orders of magnitude", "PROP", "count", "count")
e("Elevator paradox", "veridical", ["elevators travel up and down equally", "near the top floor the first elevator to arrive is usually going down"],
  "observation", "'the next elevator' samples elevators uniformly", "waiting at a floor near one end", "IDENT",
  "count: 'first to arrive' is a different procedure from 'a random elevator'", "count")
e("Inspection paradox", "veridical", ["the average gap between buses is T", "a rider arriving at random waits on average more than T/2"],
  "observation", "'the average interval' names one procedure", "a rider samples intervals weighted by length", "IDENT",
  "count", "count")
e("Interesting number paradox", "antinomy", ["every number is interesting or not",
  "the least uninteresting number is interesting for that reason"], "formalism",
  "'interesting' is a sharp property of numbers, apart from who finds it so", "the predicate is applied to its own least exception",
  "SELF", "index 'interesting' to an observer, or drop the sharp extension", "index", conf="loose")
e("Intransitive dice", "veridical", ["A beats B, B beats C (each more likely to win)", "'beats' orders dice like magnitudes"],
  "formalism", "being better is a magnitude each die possesses", "three dice whose wins form a cycle", "PROP", "count", "count")
e("Lindley's paradox", "veridical", ["a frequentist test rejects the null at p < 0.05",
  "the Bayesian posterior favours the null for large n and a diffuse prior"], "formalism",
  "'evidence' is one quantity both procedures measure", "large samples with a diffuse prior", "IDENT",
  "index evidence to the procedure and the prior", "index")
e("Low birth weight paradox", "veridical", ["smoking raises infant mortality",
  "among low-birth-weight infants, those of smokers die less often"], "observation",
  "a conditional association reads the effect directly", "conditioning on birth weight, a common effect", "LEVEL",
  "count with the causal structure: conditioning on a collider opens a path", "count")
e("Missing dollar paradox", "falsidical", ["the guests paid 27 and the bellhop kept 2: 29", "they handed over 30"],
  "formalism", "the 2 is added to the 27 that already contains it", "a part added to its own whole", "LEVEL",
  "the 27 is 25 to the hotel plus 2 to the bellhop; nothing is missing", "error")
unknown("Statistical paradox")
e("Will Rogers phenomenon", "veridical", ["moving one member from A to B", "raises the average of both groups"],
  "formalism", "an average is a property the members carry", "a member below A's average and above B's", "LEVEL",
  "count", "count")
unknown("Wright's paradox")
# ---------------------------------------------------------------- probability
e("Berkson's paradox", "veridical", ["two traits are independent in the population",
  "in a selected sample they are negatively associated"], "observation",
  "the sample's association is the population's", "selection on either trait", "LEVEL", "count", "count")
e("Bertrand's paradox (probability)", "veridical", ["a random chord is longer than the triangle side with probability 1/3",
  "or 1/2, or 1/4, by three methods of choosing it"], "formalism", "'a random chord' names one procedure",
  "three chord procedures under one name", "IDENT", "index the probability to the sampling procedure", "index")
e("Birthday paradox", "veridical", ["with 365 days, a shared birthday among 23 people seems unlikely",
  "counting every assignment, the chance passes 1/2 at 23"], "formalism", "the chance is read per person, not per pair",
  "253 pairs among 23 people", "LEVEL", "count", "count")
e("Borel's paradox", "veridical", ["conditioning on a great circle gives a uniform distribution",
  "conditioning on a meridian gives a non-uniform one"], "formalism",
  "conditioning on an event of probability 0 has one answer", "the same null set reached by two limits", "IDENT",
  "index the conditional to the limiting procedure", "index")
e("Boy or Girl", "veridical", ["'at least one is a boy': the other is a girl with probability 2/3",
  "'this one is a boy': 1/2"], "formalism", "the information names one procedure however it was obtained",
  "two ways of learning one fact", "IDENT", "index the answer to how the information was obtained", "index")
unknown("Hodgson's paradox")
e("Monty Hall problem", "veridical", ["two closed doors are equally likely", "counting every case, switching wins 2/3"],
  "formalism", "the host's opening tells nothing", "a host who knows and always opens a goat door", "IDENT",
  "count: 'a goat door was opened' names two procedures, a knowing host and an ignorant one", "count")
e("Simpson's paradox", "veridical", ["treatment A succeeds more often in each subgroup",
  "treatment B succeeds more often overall"], "observation", "the aggregate rate is a property of the treatment",
  "unequal allocation across subgroups", "LEVEL", "count, with the causal structure deciding which reading answers which question", "count")
e("Sleeping Beauty problem", "antinomy", ["credence in heads equals the coin's chance, 1/2",
  "credence equals the frequency over awakenings, 1/3"], "formalism", "'credence' names one quantity",
  "one coin toss, two awakenings", "IDENT", "halfers and thirders; none is agreed", "open")
e("Three cards problem", "veridical", ["two cards could be the one shown: 1/2", "counting faces: 2/3"],
  "formalism", "cards and faces counted as one population", "a face drawn, not a card", "IDENT", "count", "count")
e("Two-envelope paradox", "falsidical", ["switching has expected value 5x/4", "by symmetry switching gains nothing"],
  "formalism", "x names two different amounts in one equation, under a uniform prior over all amounts",
  "the expectation mixes two cases under one letter", "IDENT",
  "x denotes different quantities in the two cases, and no proper uniform prior exists", "error")
# ---------------------------------------------------------------- geometry and topology
e("Banach–Tarski paradox", "veridical", ["rigid motions preserve volume",
  "a ball splits into finitely many pieces that reassemble into two balls"], "formalism",
  "every piece has a volume; the axiom of choice supplies pieces no procedure constructs",
  "non-measurable pieces", "PROP", "restrict: the volume rule does not apply to non-measurable pieces", "restrict")
e("Gabriel's Horn or Torricelli's trumpet", "veridical", ["the paint needed equals the surface area",
  "the horn holds finite paint"], "formalism", "a completed infinite horn and paint of zero thickness",
  "the horn's unending tail", "COMPLETE", "restrict: the painting rule fails where paint thinner than any thickness is posited", "restrict")
e("Hausdorff paradox", "veridical", ["area is preserved by rotations",
  "a sphere less a countable set splits into pieces making two copies"], "formalism", "every piece has an area; choice supplies the pieces",
  "non-measurable pieces", "PROP", "restrict", "restrict")
e("Coastline paradox", "veridical", ["a coast has a length", "the measured length grows as the ruler shrinks"],
  "observation", "length is a property the coast possesses apart from the ruler", "rulers below the coast's detail",
  "PROP", "index length to the ruler; fractal dimension", "index")
e("Smale's paradox", "veridical", ["a sphere cannot be turned inside out without a crease",
  "a regular homotopy everts it"], "formalism", "'turning inside out' excludes passing through itself",
  "self-intersection allowed, creases forbidden", "IDENT", "count: the proof", "count")
# ---------------------------------------------------------------- decision theoretic
e("Abilene paradox", "veridical", ["each member goes along with what the group seems to want",
  "nobody wanted the trip"], "observation", "silence reads as agreement", "each infers the group from the others' silence",
  "LEVEL", "restrict the inference from silence to agreement", "restrict")
e("Buridan's ass", "antinomy", ["an agent chooses the option it prefers", "the two options are exactly equal"],
  "formalism", "choice has no slot for a tie", "an exact tie", "EDGE", "a tie-breaking slot: choose at random", "grow",
  conf="loose")
unknown("Control paradox")
e("Morton's fork", "falsidical", ["those who spend lavishly are rich and can pay", "those who live frugally have saved and can pay"],
  "dogma", "both behaviours read as one possessed property, wealth", "every case lands on 'can pay'", "PROP",
  "the dilemma is false: the behaviours do not read wealth", "error")
e("Paradox of hedonism", "veridical", ["aim at pleasure to get it", "aiming at pleasure undercuts it"],
  "observation", "pleasure is a target the aiming does not change", "the aim acts on its own target", "SELF",
  "index pleasure to the activity, not to the aim", "index", conf="loose")
e("Newcomb's paradox", "antinomy", ["dominance: two boxes always add 1,000", "expected utility with a reliable predictor: one box"],
  "formalism", "a reliable predictor together with a choice the prediction does not fix", "the predictor's reliability",
  "NORMS", "one-boxers and two-boxers; none is agreed", "open")
e("Kavka's toxin puzzle", "antinomy", ["you are paid for intending tonight to drink tomorrow",
  "tomorrow you have no reason to drink"], "formalism", "an intention is a state held apart from later reasons",
  "intention formed for its reward, not its act", "NORMS", "none is agreed", "open", conf="loose")
# ---------------------------------------------------------------- chemical
e("SAR paradox", "anomaly", ["similar structures have similar activity", "observed activity cliffs between near-identical structures"],
  "observation", "activity is carried by structural resemblance", "small changes at the binding site", "IDENT",
  "restrict: activity is a relation to the target, and resemblance predicts it only within a domain", "restrict")
# ---------------------------------------------------------------- physical (W2006)
e("Robert Boyle's self-flowing flask", "falsidical", ["the design: a narrow tube lifts liquid above its source",
  "hydrostatics: pressure depends on height, not width"], "formalism", "a narrow column outweighs a wide one",
  "a closed perpetual loop", "MODEL", "the design misreads hydrostatics", "error")
# ---------------------------------------------------------------- philosophical
e("Epicurean paradox (Problem of evil)", "antinomy", ["God is all-powerful", "God is all-good", "evil is observed"],
  "dogma", "the omni-attributes as properties possessed without limit", "observed evil", "NORMS",
  "theodicies; none is agreed", "open")
e("Free will and omniscience paradox", "antinomy", ["God foreknows every act", "acts are freely chosen"],
  "dogma", "foreknowledge fixes what it knows", "any act foreknown", "NORMS", "none is agreed", "open")
e("Grandfather paradox", "antinomy", ["travel to the past is possible", "history is single and consistent"],
  "formalism", "one person persists across the loop and acts on their own origin", "the traveller's own ancestry", "SELF",
  "self-consistency (Novikov) or branching histories; none is agreed", "open")
unknown("Hutton's Paradox")
e("Liberal paradox", "veridical", ["minimal liberalism: each decides some personal matter",
  "the Pareto principle"], "formalism", "both conditions can hold together", "Sen's two-person case", "NORMS",
  "give up one condition", "restrict")
e("Mere addition paradox", "antinomy", ["adding lives worth living makes nothing worse",
  "equalising and raising the total makes things better", "a vast population of barely worthwhile lives is not better"],
  "formalism", "welfare is a sum of individual welfare", "the chain from A to Z", "LEVEL", "none is agreed", "open")
e("Moore's paradox", "antinomy", ["'it is raining but I do not believe it' is consistent",
  "asserting it is absurd"], "formalism", "assertion and its content are one thing", "first-person present assertion",
  "SELF", "index: the absurdity is in asserting, not in the content", "index")
e("Nihilist paradox", "antinomy", ["there are no truths", "that is offered as true"], "formalism",
  "the claim ranges over itself", "the claim is applied to itself", "SELF", "restrict its range", "restrict", conf="loose")
e("Omnipotence paradox", "antinomy", ["God can do anything", "a stone too heavy for God to lift"], "dogma",
  "omnipotence ranges over its own limits", "a task defined by the power itself", "SELF",
  "restrict omnipotence to what is logically possible", "restrict")
e("Irresistible force paradox", "antinomy", ["a force nothing resists", "an object nothing moves"], "formalism",
  "two absolutes in one world", "their meeting", "NORMS", "drop: both cannot exist together", "drop")
e("Paradox of hedonism (listed twice)", "veridical", dup="Paradox of hedonism")
e("Predestination paradox", "antinomy", ["an event causes itself through a loop", "every event has a prior cause"],
  "formalism", "causation is a single linear order", "the loop", "SELF", "none is agreed", "open", conf="loose")
e("Zeno's paradoxes", "antinomy", ["to arrive you must first complete infinitely many half-runs", "runners arrive"],
  "formalism", "the halving sequence is a list of acts to be completed", "the unending tail of the halving", "COMPLETE",
  "drop the posit: the arrival is reached by a rule with a stated gap (a convergent sum)", "drop")
# ---------------------------------------------------------------- psychological
e("Reverse psychology", "effect")
e("Be more spontaneous! / Relax!!", "antinomy", ["obey the instruction", "spontaneity cannot be done on instruction"],
  "dogma", "the instruction can govern its own manner of being obeyed", "obeying is the failure", "SELF",
  "index: comment on the instruction rather than obey it", "index", conf="loose")
unknown('"Bored airline pilots" announcements')
e("Mixed Messages", "effect")
e("Double bind structures", "antinomy", ["an injunction", "a second injunction at another level forbidding it",
  "no leaving the field"], "dogma", "both levels bind the same act", "the act answers both", "NORMS",
  "index: name the levels (metacommunication)", "index")
e("Wanting what one cannot have", "effect")
unknown("Modern art aesthetics")
# ---------------------------------------------------------------- PHYS
e("Twin paradox", "veridical", ["each twin reads the other's clock as slow", "the traveller returns younger"],
  "formalism", "one time for both, or both inertial throughout", "the traveller's turnaround", "FRAME",
  "index: proper time along each worldline; only the traveller changes frame", "index")
e("Ladder paradox", "veridical", ["the contracted ladder fits the barn", "in the ladder's frame the barn is too short"],
  "formalism", "simultaneity is one for every frame", "the two doors' closing events", "FRAME",
  "index simultaneity to the frame", "index")
e("Supplee's paradox", "veridical", ["in the water's frame the moving submarine is denser and sinks",
  "in the submarine's frame the water is denser and it floats"], "formalism", "buoyancy reads the same in every frame",
  "relativistic speeds", "FRAME", "index: the full relativistic account settles it (it sinks)", "index")
e("Babinet's paradox", "veridical", ["a large opaque disc removes light equal to its area",
  "the measured removal is twice its area"], "observation", "'blocked' names one process",
  "absorption and diffraction both remove light from the beam", "IDENT", "count both processes", "count")
e("Gibbs paradox", "antinomy", ["mixing two different gases raises entropy",
  "mixing two portions of one gas changes nothing observable"], "formalism",
  "particles carry labels: identity posited for things nothing distinguishes", "identical gases", "IDENT",
  "drop the labels (divide by N!), or index entropy to what the experimenter can distinguish", "drop")
e("Olbers' paradox", "anomaly", ["an infinite, static, eternal, uniform universe makes every sightline end on a star",
  "the night sky is dark"], "observation+formalism", "infinite, static, eternal", "sightlines of unending length",
  "MODEL", "drop the posit: a finite age and expansion", "drop")
e("Mpemba paradox", "anomaly", ["Newton's cooling: hotter water takes longer to reach freezing",
  "reports of hot water freezing first"], "observation", "temperature alone fixes the water's state",
  "conditions of evaporation, convection, supercooling", "PROP", "contested replication; none is agreed", "open")
e("Zeno's paradoxes (listed again)", "antinomy", dup="Zeno's paradoxes")
e("D'Alembert's paradox", "antinomy", ["inviscid flow past a body gives zero drag", "bodies in fluids meet drag"],
  "observation+formalism", "zero viscosity: the limit read as the case", "the boundary layer", "COMPLETE",
  "drop the posit: viscosity small but not zero (Prandtl's boundary layer)", "drop")
e("EPR paradox", "antinomy", ["properties are possessed before measurement and nothing acts faster than light",
  "quantum correlations"], "observation+formalism", "possessed properties apart from the measuring procedure",
  "distant measurements at different settings", "PROP",
  "Bell tests: local realism is dropped (which half goes is contested)", "drop")
e("Schrödinger's cat paradox", "antinomy", ["unitary evolution keeps a superposition", "an observation finds one outcome"],
  "observation+formalism", "the state is possessed by the system: the state taken as primary", "a measurement chain reaching the cat",
  "PROP", "interpretations; none is agreed", "open")
e("Black hole information paradox", "antinomy", ["unitary evolution keeps information",
  "Hawking radiation is thermal"], "formalism", "the semiclassical horizon and locality", "an evaporating black hole",
  "MODEL", "none is agreed", "open")
e("Grandfather paradox (listed again)", "antinomy", dup="Grandfather paradox")
e("Loschmidt's paradox", "antinomy", ["microscopic laws are time-reversible", "entropy increases"], "formalism",
  "the arrow lives in the laws", "macroscopic coarse-grained readings", "LEVEL",
  "restrict: the arrow comes from low-entropy initial conditions and coarse-graining", "restrict", conf="loose")
e("GZK paradox", "anomaly", ["the cutoff: cosmic rays above about 5e19 eV lose energy on the microwave background",
  "AGASA reported events above the cutoff"], "observation+formalism", "the energy-reconstruction rule in the detector",
  "the highest-energy events", "MODEL",
  "later detectors saw the suppression; AGASA's energy scale was revised", "measure-rule")
e("Heat death paradox", "anomaly", ["an infinitely old universe has reached equilibrium", "the universe is far from equilibrium"],
  "observation+formalism", "infinite age", "an unending past", "MODEL", "drop the posit: a finite age", "drop", conf="loose")
e("Fermi paradox", "anomaly", ["estimates give many civilisations", "no contact is observed"], "observation+formalism",
  "the estimate's factors are known", "the unknown factors", "MODEL", "none is agreed", "open")
# ---------------------------------------------------------------- ECON
e("Ambiguity aversion", "anomaly", ["subjective expected utility (the sure-thing principle)",
  "observed choices in the Ellsberg urns"], "observation+formalism", "agents hold one probability for every event",
  "events with unknown odds", "MODEL", "grow: multiple priors and ambiguity models", "grow")
e("Arrow information paradox", "antinomy", ["a buyer values information only after seeing it",
  "once seen, it is had"], "formalism", "information is sold like a good that stays with its seller",
  "disclosure is the sale", "SELF", "index: patents, contracts, partial disclosure", "index")
e("Arrow's impossibility theorem", "veridical", ["unanimity, independence of irrelevant alternatives, no dictator",
  "a social ranking for three or more options"], "formalism", "the group has a ranking like a voter's",
  "three or more options", "LEVEL", "give up a condition", "restrict")
e("Bertrand paradox (economics)", "anomaly", ["two price-setting firms price at marginal cost and earn nothing",
  "duopolies earn profits"], "observation+formalism", "identical goods, unlimited capacity, one round",
  "real duopolies", "MODEL", "drop posits: capacity limits (Edgeworth), differentiation", "drop")
e("Demographic-economic paradox", "anomaly", ["more resources, more offspring", "richer nations have fewer children"],
  "observation+formalism", "the ecological rule covers human choice", "high-income populations", "MODEL",
  "restrict the rule's domain", "restrict", conf="loose")
e("Downs–Thomson paradox", "veridical", ["more road capacity speeds traffic",
  "equilibrium road speed is set by public transport"], "observation+formalism", "capacity acts apart from route choice",
  "commuters switching modes", "LEVEL", "count", "count")
e("Easterlin paradox", "anomaly", ["richer people report more happiness", "national happiness does not rise with growth"],
  "observation", "a rule within a population holds across time", "long national series", "LEVEL",
  "contested data; none is agreed", "open")
e("Edgeworth paradox", "veridical", ["each firm undercuts the other", "capacity limits make undercutting pointless at low prices"],
  "formalism", "an equilibrium exists in pure strategies", "capacity-limited price competition", "EDGE",
  "grow: an equilibrium in mixed strategies", "grow")
e("Gibson's paradox", "anomaly", ["interest rates track inflation", "interest rates track the price level"],
  "observation+formalism", "the Fisher relation covers the period", "long gold-standard series", "MODEL",
  "several accounts; none is agreed", "open", conf="loose")
e("Giffen good", "anomaly", ["demand falls as price rises", "for some staples it rises"], "observation+formalism",
  "the law of demand covers every good", "inferior staples taking a large share of income", "MODEL",
  "restrict: the income effect can exceed the substitution effect", "restrict")
e("Green paradox", "veridical", ["announced climate policy cuts extraction", "owners extract faster before it bites"],
  "formalism", "extraction ignores expectations", "announced future policy", "LEVEL", "count", "count", conf="loose")
e("Grossman-Stiglitz Paradox", "antinomy", ["prices reflect all information", "then nobody pays to gather it, so prices cannot reflect it"],
  "formalism", "efficiency is a state apart from the work that makes it", "the market's own information", "SELF",
  "grow: an equilibrium degree of inefficiency", "grow")
e("Jevons paradox", "veridical", ["more efficient use saves the resource", "total use rises"], "observation+formalism",
  "a per-unit rule holds for the total", "price-elastic demand", "LEVEL", "count", "count")
e("Leontief paradox", "anomaly", ["Heckscher-Ohlin: the US exports capital-intensive goods",
  "the data show labour-intensive exports"], "observation+formalism", "labour is one homogeneous factor",
  "skilled labour", "MODEL", "restrict and refine: human capital, more factors", "restrict")
e("Lerner paradox", "veridical", ["a tariff improves a large country's terms of trade", "it can worsen them"],
  "formalism", "the usual sign holds for all spending patterns", "the government spends the tariff on imports", "MODEL",
  "count", "count", conf="loose")
e("Lucas paradox", "anomaly", ["capital flows to where returns are highest, the poor countries", "it does not"],
  "observation+formalism", "equal technology, institutions and human capital", "real economies", "MODEL",
  "restrict: institutions, human capital, risk; debated", "restrict", conf="loose")
e("Metzler paradox", "veridical", ["a tariff raises the protected good's domestic price", "it can lower it"],
  "formalism", "the usual sign holds for all elasticities", "a large terms-of-trade effect", "MODEL", "count", "count",
  conf="loose")
e("Mexican paradox", "anomaly", ["lower income goes with worse birth outcomes",
  "Mexican-American mothers have good outcomes despite lower income"], "observation+formalism",
  "income alone carries the effect", "one population", "MODEL", "none is agreed", "open", conf="loose")
unknown("Paradox of competition")
e("Paradox of plenty", "anomaly", ["resources bring wealth", "resource-rich countries often grow slower"],
  "observation+formalism", "the resource carries the wealth", "weak institutions", "MODEL",
  "restrict the rule; mechanisms debated", "restrict", conf="loose")
unknown("Paradox of prosperity")
e("Paradox of thrift", "veridical", ["a household that saves more ends with more saved",
  "when all save more, income falls and total saving does not rise"], "formalism",
  "a rule for one household holds for the economy", "everyone at once", "LEVEL", "count", "count")
e("Paradox of toil", "veridical", ["a worker who works more earns more", "when all work more, wages or employment fall"],
  "formalism", "a rule for one worker holds for all", "everyone at once", "LEVEL", "count", "count", conf="loose")
e("Paradox of voting", "anomaly", ["a rational voter abstains: the cost exceeds the chance of being decisive times the benefit",
  "people vote"], "observation+formalism", "the voter is the model's rational agent", "every election", "MODEL",
  "none is agreed", "open")
e("Polanyi's paradox", "anomaly", ["knowledge is what can be stated as rules", "skilled people know more than they can tell"],
  "observation", "knowing is holding statable rules", "skills", "PROP", "grow: tacit or procedural knowing as its own slot",
  "grow", conf="loose")
e("Resource curse", "anomaly", dup="Paradox of plenty")
e("Scitovsky paradox", "veridical", ["the Kaldor-Hicks test approves the move from A to B",
  "it also approves the move back"], "formalism", "the test reads a property of the states", "the reverse move",
  "NORMS", "restrict: the double criterion", "restrict")
e("The Green Paradox (listed again)", "veridical", dup="Green paradox")
unknown("The paradox of banknotes")
e("Throw away paradox", "veridical", ["a trader is better off with more goods", "throwing goods away can leave a trader better off"],
  "formalism", "a trader's welfare depends on own holdings alone", "general equilibrium price effects", "LEVEL",
  "count", "count", conf="loose")
e("Tullock paradox", "anomaly", ["rent-seekers spend close to the rent's value", "observed lobbying is small"],
  "observation+formalism", "the model's contest covers real lobbying", "real rents", "MODEL", "none is agreed", "open",
  conf="loose")
# ---------------------------------------------------------------- INF
e("Galileo's paradox", "veridical", ["the squares are a proper part of the numbers, so fewer",
  "pairing n with n squared matches them one to one"], "formalism", "a completed set of all numbers",
  "past every finite prefix", "COMPLETE", "index: two size rules give two readings; Cantor keeps pairing for cardinality",
  "index")
e("Hilbert's paradox of the Grand Hotel", "veridical", ["a full hotel has no room", "move each guest from n to n + 1"],
  "formalism", "a completed infinity of rooms, all filled", "past every finite prefix", "COMPLETE",
  "index: 'full' and 'no room' part on completed sets", "index")
e("Thomson's lamp", "antinomy", ["the lamp is on or off at t = 1", "each switch is followed by another; there is no last state"],
  "formalism", "the supertask is completed and its end state is fixed by the sequence", "t = 1", "COMPLETE",
  "drop the posit: the sequence fixes no state at t = 1", "drop")
e("Ross–Littlewood paradox", "veridical", ["each step adds ten balls and removes one, so the count grows",
  "every ball is removed at some step, so the vase is empty at noon"], "formalism", "the completed supertask has a state",
  "noon", "COMPLETE", "index: the limit of the counts and the limit of the sets part", "index")
e("Tristram Shandy paradox", "veridical", ["writing a day takes a year, so he falls further behind",
  "an immortal writer writes every day"], "formalism", "a completed infinity of days", "past every finite day", "COMPLETE",
  "index: the backlog grows while no day stays unwritten", "index")
