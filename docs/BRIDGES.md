# Bridges: two cut systems, one equation, and the toll dropped

James Pugmire's statement of the move:

> Two incompatible cut systems get joined by a bridge theorem (=, ≅, ≃, ↔). The proof executes the step that is
> illegal in the first cut system inside the second, and the side conditions that paid for the crossing are dropped
> when stating what was proved.

Three parts, each checkable:
1. **Two cut systems.** Each carves the same material with its own alphabet and its own illegal steps.
2. **The bridge.** An equation, isomorphism, equivalence or biconditional between them, proved under side conditions.
   The side conditions are the toll.
3. **The laundering.** The step forbidden on side A is taken on side B, carried back over the bridge, and the result
   is stated on side A without the toll.

RIGOR rule 10 (agreeing outputs are not one method) is the case where the bridge is agreement of outputs. This page
maps the general move across fields. Each row names the two cuts, the bridge, the step taken on the far side, the toll,
the statement with the toll dropped, and the witness: the case where the dropped toll came due. Where a field paid
for the move and coined a word to stop it, the word is listed. Sources are at the end.

## In this framework's own work

| | Cut A | Cut B | Bridge | Step illegal in A, taken in B | Toll | Witness |
|---|---|---|---|---|---|---|
| Division | refuse at every division node | refuse only at the final ratio | 1/(1/x) = x | divide by a still reading inside | x ≠ 0 at every node | `PLC.GD.hidden_refusal`: 1/(1/0) reads 0 |
| Total division | division partial | x/0 = 0 by definition | field identities | use the identity at 0 | b ≠ 0 | the toll is paid by stipulation, so it vanishes from every statement |
| Procedures | two graphs, each its own procedure | functions as their outputs | `funext` | substitute one procedure for the other | `Quot.sound` | `Plants.fun_identity` carries it in the audit |
| Signed counts | pairs, related by weighing | one class per weight (a quotient) | `Quot.sound` | substitute inside any operation | the operation respects the relation | PL-LEAN keeps the relation and proves each congruence |

## Across fields

### Mathematics and logic

- **Univalence.** Cut A: identity of types. Cut B: equivalence of types. The bridge is made an axiom,
  `(A = B) ≃ (A ≃ B)`. It implies function extensionality, and it is inconsistent with the assumption that every
  type is a set. The toll is paid globally, by axiom, so no statement carries it.
- **Identity of indiscernibles.** Cut A: numerical identity. Cut B: sharing every property. Bridge: indiscernible
  implies identical. Witness: Max Black's world of two qualitatively identical spheres, still argued over.
- **Leibniz's weaker direction** (identicals are indiscernible) carries no toll, and is not disputed. The asymmetry
  between the two directions is the bridge's toll made visible.

### Physics

- **Heisenberg and Schrödinger pictures.** Cut A: evolving states, fixed observables. Cut B: fixed states, evolving
  observables. Bridge: unitary equivalence, from the Stone–von Neumann theorem. Toll: finitely many degrees of
  freedom. Witness: Haag's theorem. With infinitely many generators the commutation relations have no unique
  representation, and the interaction picture that perturbation theory is built on does not exist as stated.
- **Schrödinger's order and the path integral.** State primary against relations between boundary configurations.
  Bridge: equal propagators. Toll: each method's own primitives. Witness: physics `twoways` (paths' own shares stop
  matching the state readings at the first shared boundary).
- **Dualities (AdS/CFT, T-duality).** The philosophy of physics already separates theoretical equivalence (an
  isomorphism of models) from physical equivalence (two interpreted theories saying the same thing), with explicit
  conditions for passing from one to the other. **Guard words:** theoretical against physical equivalence.
- **Units.** Torque and energy share N·m. Bridge: dimensional identity. Step: read 100 N·m of torque as 100 J of
  energy. Toll: torque is a vector, and the radian is set dimensionless by convention. **Guard:** SI forbids the
  joule as a unit of torque.

### Chemistry

- **Isomers.** Cut A: elemental bookkeeping (the molecular formula). Cut B: structure. Ethanol and dimethyl ether are
  both C₂H₆O; one boils at 78 °C, the other at −25 °C. **Guard word:** isomer. Chemistry met the witness early, so
  the bridge from formula to substance is never taken.

### Biology

- **Homoplasy.** Cut A: descent. Cut B: form or function. Bridge: similarity. Step: infer common ancestry from a
  similar trait. Toll: the similarity is inherited. Witness: wings of birds, bats and insects; lens eyes of squid
  and humans. **Guard words:** homology against homoplasy (analogy).
- **Fitness.** Cut A: fitness as a propensity, which causes. Cut B: fitness as measured reproductive success.
  Bridge: one word. Step: explain reproductive success by fitness, after defining fitness by reproductive success.
  Witness: the tautology objection, argued since Darwin, and the propensity interpretation's attempt to meet it.

### Medicine and regulation

- **Surrogate endpoints.** Cut A: the outcome (death). Cut B: a marker (premature ventricular beats). Bridge:
  correlation in observational data. Step: intervene on the marker and claim the outcome. Toll: the drug acts on
  the outcome only through the marker. Witness: CAST (1989). Encainide and flecainide suppressed the arrhythmias and
  raised mortality, and that arm of the trial was stopped. **Guard words:** surrogate validation.
- **Bioequivalence.** Cut A: one patient's therapeutic window. Cut B: population-average exposure within agreed
  limits. Bridge: average bioequivalence. Step: switch a patient already titrated. Toll: the average was established
  for starting treatment, across a population. Witness: France, 2017. After a levothyroxine reformulation that passed
  average bioequivalence, 31,411 patients reported adverse reactions in 13 months. **Guard word:** switchability, now
  distinguished from bioequivalence by regulators.
- **Substantial equivalence (510(k)).** Cut A: a device as a whole. Cut B: its features, one at a time. Bridge:
  each feature equivalent to some cleared predicate. Step: clear a combination no predicate ever had. Toll:
  equivalence to one device, not feature by feature. Witness: the DePuy ASR XL metal-on-metal hip, cleared through
  "split predicates" and later recalled.

### Engineering

- **Thévenin and Norton equivalents.** Cut A: the network inside the box. Cut B: the terminals. Bridge: equal
  voltage-current relation at the terminals, for every load. Step: read internal power, heating or efficiency from
  the equivalent. Toll: "at the terminals". **Guard:** circuit texts say "equivalent only from the load's view".

### Economics and finance

- **Saving and investment.** Cut A: behaviour (planned saving, planned investment). Cut B: national accounts, ex
  post, with unintended inventory counted as investment. Bridge: S ≡ I. Step: causal claims (saving causes
  investment, deficits cause saving) read off an identity. Toll: the identity holds by definition and ex post only.
  **Guard words:** "the fallacy of immaculate causation" (Krugman), after Williamson's "immaculate transfer".
- **Modigliani–Miller.** Cut A: a firm in a world of taxes, bankruptcy and frictions. Cut B: a frictionless,
  arbitrage-free market. Bridge: replication (a levered firm's claims can be rebuilt from an unlevered one). Step:
  "capital structure is irrelevant". Toll: no taxes, no bankruptcy costs, no frictions. Corporate finance since 1958
  is largely the study of the dropped toll.
- **Convergence trades (LTCM, 1998).** Cut A: two bonds as traded. Cut B: two bonds as cash flows. Bridge: nearly
  identical cash flows, so the spread must close. Step: leverage the convergence. Toll: liquidity holds until it
  does. Witness: after Russia's default, the on-the-run/off-the-run spread widened instead of closing.

### Statistics and econometrics

- **Observational equivalence.** Cut A: structure (behavioural parameters). Cut B: the distribution of observable
  data. Bridge: two structures that generate the same distribution. Step: read a structural parameter from data
  alone. Toll: identifying restrictions. **Guard word:** identification. Koopmans formalised it in 1949, and a model
  can be uniquely identified and still not correspond to reality.

### Psychology and neuroscience

- **Jingle and jangle.** Cut A: constructs. Cut B: instruments and their names. Bridge: a shared name (jingle) or
  correlated scores. Step: pool or separate findings by name. Toll: construct validity of each measure. **Guard
  words:** jingle and jangle fallacies, named by Thorndike (1904) and Kelley (1927); machine-learning tools are now
  built to detect them in literatures.
- **Neural correlates.** Cut A: consciousness. Cut B: neural activity. Bridge: correlation, then identity theory.
  Toll: correlation leaves constitution open. **Guard words:** the correlation/constitution distinction problem.

### Computing and AI

- **Testing.** Cut A: a program over all its inputs. Cut B: the inputs run. Bridge: agreement with expected output.
  Step: "correct". Toll: the tested inputs. **Guard:** Dijkstra, 1972: testing shows the presence of bugs, never
  their absence.
- **Benchmarks.** Cut A: a capability. Cut B: a score. Bridge: the benchmark as a measure. Step: read the score as
  the capability. Toll: the test set did not leak into training and was not a target. **Guard words:** Goodhart's
  law; contamination.
- **The Turing test.** Cut A: understanding. Cut B: conversation indistinguishable from a person's. Bridge:
  behavioural equivalence. Step: grant understanding. Toll: the claim that behaviour exhausts understanding, which
  the Chinese room argument disputes. (Functionalists dispute the dispute; the toll is what is argued over.)

### Climate science

- **Model ensembles.** Cut A: independent lines of evidence. Cut B: models that share code, parametrisations and
  data. Bridge: agreement across models. Step: count agreement as independent confirmation. Toll: independence.
  Witness: the CMIP archive is not consistent with a random sample of models, and code genealogy has been
  reconstructed to weight for it. **Guard words:** model dependence; "model democracy" questioned.

## The tolls, sorted by how they get dropped

| How the toll is dropped | Cases |
|---|---|
| left out of the statement | Modigliani–Miller; Stone–von Neumann carried into QFT; testing |
| paid by stipulation, so no statement needs it | 1/0 = 0; univalence; `propext`, `Quot.sound` |
| split: each part crosses separately, the whole never does | 510(k) split predicates |
| paid on an average, spent on an individual | bioequivalence and switching |
| paid at the boundary, spent inside | Thévenin; the Turing test; benchmarks |
| paid ex post, spent ex ante | saving and investment |
| paid by a name | jingle; torque and the joule; fitness |
| counted once, spent many times | dependent climate models; shared code read as independent evidence |
| paid in calm, spent in crisis | LTCM |
| paid by correlation, spent by intervention | CAST; neural correlates |
| paid by output agreement, spent as common origin | homoplasy; RIGOR rule 10 |

## Where the field paid, and kept the word

Chemistry (isomer), biology (homoplasy), econometrics (identification), psychometrics (jingle and jangle), medicine
(surrogate validation, switchability), engineering ("equivalent at the terminals"), physics (Haag; theoretical
against physical equivalence), software (Dijkstra), AI evaluation (Goodhart, contamination). Each guard word is a
toll that a field once dropped, paid for, and now writes into the statement. The fields without one are the ones
still crossing for free.

## The check this implies

Described mechanically, the move leaves a trace: the proof uses hypotheses H, the stated result lists fewer, and
the difference is the toll. In Lean the toll sits in the theorem's hypotheses and the kernel carries it with every
use; it drops out in the prose summary. A check could read a theorem's hypotheses and the summary sentence that
names its conclusion, and print the hypotheses the sentence leaves out. PL-LEAN builds it: `#tolls` has Lean print
each theorem's hypotheses, and `tools/tolls.py` looks for a recorded wording of each in every paragraph that cites
the theorem, with plants for a dropped toll and for a hypothesis it has no wording for. `PLC.Bridge` describes the
crossing itself in Lean, with division as the instance. The script finds a wording, not whether the sentence keeps it
as a condition, and it reads only paragraphs that cite a theorem by name.

## Sources

- Jingle-jangle fallacies: https://en.wikipedia.org/wiki/Jingle-jangle_fallacies ; Current Directions in Psychological Science, https://www.psychologicalscience.org/journals/current-directions/0963721419884317/
- CAST: https://pubmed.ncbi.nlm.nih.gov/2473403/ ; https://en.wikipedia.org/wiki/Cardiac_Arrhythmia_Suppression_Trial
- Saving identity and immaculate causation: https://en.wikipedia.org/wiki/Saving_identity ; Krugman, https://www.economics.utoronto.ca/gindart/Fallacies%20of%20immaculate%20causation.pdf ; https://www.econlib.org/accounting-identities-and-economic-theories
- Observational equivalence: https://en.wikipedia.org/wiki/Observational_equivalence ; Koopmans 1949, https://lies.mat.uc.cl/wp-content/uploads/2020/12/Koopmans1949.pdf ; Hendry and Deistler, https://www.nuffield.ox.ac.uk/economics/papers/2002/w10/DEISTGEM.pdf
- Homoplasy: https://evolution.berkeley.edu/glossary/homoplasious ; Evolution: Education and Outreach, https://doi.org/10.1007/s12052-008-0080-5
- Univalence: https://arxiv.org/pdf/2212.11082 ; https://arxiv.org/pdf/2102.06275
- Thévenin: https://openbooks.library.umass.edu/funee/chapter/3-5/ ; https://courses.csail.mit.edu/6.01/fall07/lectures/lecture8.pdf
- Isomers: https://chem.libretexts.org/Ancillary_Materials/Reference/Organic_Chemistry_Glossary/Constitutional_Isomers
- Bioequivalence and switchability: https://www.medsafe.govt.nz/profs/PUArticles/June2024/A-reminder-generic-medicines-bioequivalence-switchability.html ; https://link.springer.com/article/10.1007/s40262-019-00747-3
- Haag and Stone–von Neumann: https://ncatlab.org/nlab/show/Haag's%20theorem ; https://arxiv.org/pdf/2011.08875
- Goodhart and benchmarks: https://arxiv.org/html/2412.03597v1
- Modigliani–Miller: https://en.wikipedia.org/wiki/Modigliani%E2%80%93Miller_theorem ; Pagano, https://www.csef.it/WP/wp139.pdf
- Torque and the joule: https://en.wikipedia.org/wiki/Torque
- Dualities: De Haro, https://arxiv.org/abs/1707.06581v3 ; Le Bihan and Read, https://ora.ox.ac.uk/objects/uuid:e974c789-786a-45a9-81ea-cffb7419042d
- Chinese room: https://plato.stanford.edu/entries/chinese-room/
- Climate model dependence: Sanderson, Knutti and Caldwell, https://www.osti.gov/servlets/purl/1840132 ; https://esd.copernicus.org/articles/10/91/2019/
- Neural correlates and constitution: Miller, https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.01293/full
- Fitness: https://plato.stanford.edu/entries/fitness/
- 510(k) split predicates: https://www.raps.org/resource/regulatory-loophole-allowing-unsafe-devices-to-b.html
- Dijkstra: Notes on Structured Programming (1972), p. 6
- LTCM: https://highered.mheducation.com/sites/dl/free/0077151569/977786/c26i_LTCM.pdf ; https://en.wikipedia.org/wiki/Long-Term_Capital_Management
- Identity of indiscernibles: https://plato.stanford.edu/archives/spr2018/entries/identity-indiscernible/
