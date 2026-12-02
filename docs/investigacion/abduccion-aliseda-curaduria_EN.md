*English · [Español](abduccion-aliseda-curaduria.md)*

# Atocha Aliseda — *Abductive Reasoning*
## High-yield ideas, a guided reading path, and connections for research

**Source worked:** Atocha Aliseda, *Abductive Reasoning: Logical Investigations into Discovery and Explanation*, Springer, 2006, 245 pages. Local PDF: `Downloads/Abductive_reasoning.pdf`.

**SHA-256 fingerprint of the source read:** `d6b13a9594b2920636afd068fd73a3b93d6b4182bc4e32e8f78d49159e38fe70`

**Nature of this document:** a curation of ideas. It is not a chapter-by-chapter summary or a full translation. It selects theses, distinctions, and mechanisms worth reading directly in the book, makes them navigable, and connects them — where relevant — to `dynamic-incident-response-es` and `investigaciones`.

**Provenance conventions**

- **[SOURCE]**: faithful paraphrase of a thesis or construction from the book. Page numbers are the printed ones in the volume.
- **[READING]**: an interpretation that emerges from connecting different parts of the book.
- **[APPLICATION]**: a proposed use in research, forensic analysis, or agent engineering; not attributed to Aliseda.
- **[LIMIT]**: a condition, omission, or point the book leaves open.

---

## 1. The thesis that organizes the whole book

### The right question isn't "is there a logic of discovery?"

**[SOURCE]** "Discovery" mixes several operations: conceiving an idea, working with it, evaluating it, modifying it, justifying it, and finally incorporating it as theory. That's why the classic question is too compact. Aliseda proposes shifting it toward **logics of generation and evaluation**: how candidates are generated and how they are evaluated, tested, or discarded (pp. 3–26, especially pp. 6–10 and 21–26).

**[READING]** The move matters because it avoids two symmetric errors:

1. treating a creative intuition as if it were already knowledge;
2. treating creativity as so private that it admits no discipline at all.

Generation can be heuristic, historical, or computational; evaluation can be logical, empirical, pragmatic, or comparative. There doesn't need to be a universal algorithm for there to be partial, auditable rules.

**[APPLICATION]** In a research effort, it's worth recording each proposal as a sequence rather than a single conclusion:

```text
unexpected observation
→ explanatory candidates
→ consistency conditions
→ discriminating predictions
→ tests and counterexamples
→ update of the working theory
```

This is more precise than writing "the cause was discovered." It also matches the investigative logic of `dynamic-incident-response-es`: detect, verify, scope, act, and re-enter the cycle if new evidence appears.

**[LIMIT]** Aliseda doesn't promise a general theory of human creativity. Her formal analysis concentrates mainly on problems where the observation can be represented in logic and where the explanation is built within an already-available conceptual framework.

### Three questions that shouldn't be conflated

**[SOURCE]** The work separates three questions that tend to get compressed into one:

- **Purpose:** what is being sought when we speak of a logic of discovery?
- **Search:** what methods or formalisms were attempted?
- **Achievement:** what was actually accomplished with those methods?

The gap between the initial ambition and the result obtained is methodological data, not a failure to hide (pp. 8–10, 24–26).

**[APPLICATION]** Every research project should have an equivalent table: "promise," "mechanism actually implemented," "evidence available," and "what still isn't demonstrated." It's a defense against claim inflation.

---

## 2. The most productive distinctions

### 2.1 Abduction as product and as process

**[SOURCE]** "Abduction" can name the finished product — an explanation — or the process that constructs it. The product can be inspected with logical criteria; the process includes search, candidate ordering, memory, habits, and computational strategy (pp. 32–33).

**Why it matters:** a good explanatory argument doesn't prove that the psychological path that produced it was good. Conversely, an ingenious process doesn't guarantee that its product is consistent or explanatory.

**[APPLICATION]** Always keep two artifacts separate:

- **Generation record:** which observation triggered the search, which candidates appeared, and in what order.
- **Evaluation object:** which hypothesis survived, which premises it uses, which predictions it produces, and what could refute it.

In `investigaciones`, this can live alongside the provenance matrix: one entry for where the hypothesis came from, another for the argument that sustains it.

### 2.2 Abduction as construction and as selection

**[SOURCE]** There is a first task: constructing possible explanations. There is a second: selecting among them. The "best explanation" isn't obtained by logic alone; it depends on contextual preferences, testing cost, simplicity, measurement availability, and the purpose of the research (pp. 33–34, 46–51).

**[READING]** This distinction keeps a hypothesis ranking from disguising itself as a hypothesis generator. A system can be very good at exploring candidates and very bad at choosing; or the reverse.

**[APPLICATION]** Don't use a single opaque score for both phases. A hypothesis record should keep at least:

| Field | Question |
|---|---|
| Candidate | What explanation is proposed? |
| Coverage | What facts does it explain? |
| Compatibility | Does it clash with background knowledge? |
| Minimality | Does it include unnecessary assumptions? |
| Discrimination | What observation separates it from its rivals? |
| Cost | How expensive is it to test? |
| Status | Suggested, plausible, corroborated, refuted, or undetermined |

### 2.3 Abduction is not automatically "inference to the best explanation"

**[SOURCE]** The book shows that "abduction," "induction," "statistical reasoning," and "inference to the best explanation" overlap historically, but they are not stable synonyms. Aliseda reserves the main formal analysis for constructing possible explanations and leaves the selection of the best explanation as an additional layer (pp. 34–37, 46–51).

**[READING]** Modern vocabulary tends to pack three different things into the word "abduction":

1. explaining a surprising fact;
2. generalizing from cases;
3. ranking hypotheses by plausibility or probability.

If they get mixed up, a statistical conclusion looks like it generated a causal explanation, or a plausible explanation looks already confirmed.

**[APPLICATION]** In documentation, it's worth using distinct labels: **abductive generation**, **inductive generalization**, **confirmatory evaluation**, and **pragmatic selection**. If "best explanation" is used, the criterion for "best" must be declared.

### 2.4 Surprise is not an absolute datum

**[SOURCE]** Surprise depends on a background theory. The same fact can be unexpected for one theory and normal for another. That's why an abductive explanation is always relative to a body of beliefs, rules, and assumptions (pp. 30–31, 46–51, 64–75).

**[READING]** Observation doesn't arrive "naked": it arrives already cut by a language, instruments, categories, and habits of attention. This doesn't make all knowledge subjective; it makes explicit the place where theoretical load can enter.

**[APPLICATION]** For every anomaly, record:

- what was observed;
- against what expectation it was anomalous;
- what part of that expectation is data and what part is assumption;
- what other background theories would make the same fact normal.

This connects directly with the Peircean approach of `investigaciones/docs/02-peirce/peirce-monografia`: separating signal, interpretation, and habit of belief.

### 2.5 Abduction is revisable, not simply a deduction run backward

**[SOURCE]** The intuitive schema "C is observed; if A were true, C would be expected; therefore A" does not produce a necessary consequence. The hypothesis remains a suggestion, liable to be defeated by new evidence (pp. 35–37).

The form "A implies C; C; therefore A" is too poor a reconstruction: it doesn't capture surprise, testability, economy, or the background that makes the explanation relevant.

**[APPLICATION]** Every result record should keep an explicit "falsifier." If you can't say what evidence would bring the explanation down, the correct status isn't CONFIRMED but **undetermined** or **hypothesis protected by assumptions**.

---

## 3. The operative core: what makes a hypothesis promising

**[SOURCE]** Aliseda reads three criteria in Peirce that are worth keeping together:

### Explanation

The hypothesis has to make the observed fact intelligible, not merely coexist with it. The minimal formal requirement is that, added to the background theory, it allows the observation to be derived or explained.

### Testability

The hypothesis must leave open a way of being put to the test. Its initial status is that of a suggestion, not a result.

### Economy

It must be possible to work with it without opening an infinite, undifferentiated search. Economy answers both to limited resources and to the need to choose among compatible candidates.

This triad appears in the reading of Peirce that Aliseda presents on pp. 35–37, though the book's main formalism doesn't fully incorporate empirical testability or selection economy.

**[READING]** Economy isn't "always prefer the simple." It's a research-management rule: what's worth investigating first, given relevance, probability of success, cost, and the value of the information.

**[APPLICATION]** A defensible prioritization can separate four dimensions instead of hiding them in a single number:

```text
value of information
× ability to discriminate rivals
÷ cost of testing
```

The formula is a conceptual guide, not an automatic measurement. If it's quantified, the weights must be declared and not presented as facts discovered by the book.

---

## 4. The book's formal proposal

### 4.1 The minimal abductive problem

**[SOURCE]** The book presents a family of abductive-explanation styles. Depending on the chosen style, conditions of consistency, explanatory contribution, minimality, preference, and syntactic restrictions can be added. In the most demanding standard formulation, it works with a background theory `Θ`, an observation or explanandum `φ`, and a candidate explanation `α`, which must:

1. together with `Θ`, imply `φ`;
2. be consistent with `Θ`;
3. be minimal by some criterion;
4. respect a restricted syntactic form, usually atomic facts or conjunctions of facts;
5. not explain the explanandum by itself, if an external or trivial explanation is to be avoided.

It is also usually required that `Θ` alone does not already imply `φ`; otherwise there is no explanatory novelty (pp. 40–42, 64–89).

In compact notation:

```text
Θ ∪ {α} ⊨ φ
Consistent(Θ ∪ {α})
Minimal(α)
AllowedForm(α)
Θ ⊭ φ
α ⊭ φ
```

**[READING]** Minimality isn't a technical detail: it keeps an explanation from "explaining" everything just because it contains the observed fact or because it adds a whole ad hoc theory.

### 4.2 Explanation is not the same as derivability

**[SOURCE]** In the chapters on Hempel and scientific explanation, Aliseda shows that formally deriving a fact isn't enough for there to be a good explanation. A formula can be derived from itself, but that adds no understanding; there can also be rival statistical explanations that shouldn't be accepted simultaneously without reviewing the conditions (pp. 38–39, 135–146).

**[APPLICATION]** In a technical report, separate:

- **derived:** what formally follows from what;
- **explanatory:** what adds a relation that answers "why";
- **relevant:** which premises make a real difference;
- **selected:** why that explanation is prioritized over its rivals.

This keeps a causal graph or a query that "gets a match" from being treated as a complete explanation.

### 4.3 The formalism is a family, not a single recipe

**[SOURCE]** The book finds several legitimate ways to define minimality, consistency, syntactic restrictions, and the consequence relation. Formal abduction isn't fixed by a single universal algorithm (pp. 64–94, 127–133).

**[READING]** The most interesting contribution isn't "this algorithm solves abduction," but showing what hidden decisions sit inside any system that produces explanations: what counts as background, what can be abduced, what gets eliminated as redundant, which logic of consequence is accepted, and when the search stops.

---

## 5. Semantic tableaux: a technical idea worth reusing

### What a tableau does

**[SOURCE]** A semantic tableau unfolds a theory into branches. Closed branches show incompatibility; open branches preserve a possibility or a partial model. Aliseda reuses this structure, originally associated with proof and refutation, to compute explanations (pp. 95–134).

### The productive inversion

**[READING]** The same structure that serves to prove that a conclusion follows can serve to ask what's missing to close or open a branch. The explanation becomes an artifact of the search: the literals that let certain branches close, or keep others open, turn into candidates.

**[APPLICATION]** For applied research, the idea can be translated without implementing the full logic:

1. represent the working theory as rules and facts;
2. add the observation;
3. locate the incompatibilities or gaps;
4. trace which premises participate in each branch;
5. produce explanation candidates tied to that trace;
6. remove inconsistent or redundant candidates;
7. keep alternative branches instead of collapsing them prematurely.

**[LIMIT]** An open branch represents a possibility or formal model, not a confirmed real cause. The book's computational treatment relies mainly on propositional formulations; in first order, infinite branches and semi-decidability problems can appear. Furthermore, statistical explanation requires additional formalisms and is not resolved by standard tableaux (pp. 118–129, 135–146).

### A particularly reusable technical contribution: a branch's history

**[SOURCE]** In chapter 8, every occurrence of a formula in a branch keeps a history that allows it to be traced back to its origin in the theory. This makes it possible to distinguish between withdrawing an entire formula and modifying only the subcomponent that generates the conflict (pp. 188–196).

**[APPLICATION]** This principle closely resembles an evidence-provenance matrix: it's not enough to know that a conclusion failed; you need to be able to point to which premise, sub-premise, or transformation made it fail.

---

## 6. Two kinds of surprise: novelty and anomaly

**[SOURCE]** The work differentiates at least two epistemological situations:

- **Novelty:** the theory doesn't imply the observation or its negation. The fact has to be incorporated along with an explanation.
- **Anomaly:** the theory leads to the negation of, or conflicts with, the observed fact. Before explaining, part of the theory has to be revised or contracted.

This appears clearly in the discussion of abductive expansion and revision (pp. 179–200).

**[READING]** "Doesn't match the model" doesn't by itself identify whether information is missing or the model is wrong. These are distinct operations:

```text
novelty  → build explanation → expand the theory
anomaly  → repair/revise theory → build explanation → incorporate
```

**[APPLICATION]** In a research or incident-response system, classify the event before acting:

| Model state | Question | Epistemological action |
|---|---|---|
| Novelty | Did the model not expect this data, but also not prohibit it? | Look for what additional premise makes it intelligible |
| Anomaly | Did the model expect the opposite? | Review premises, sensors, definitions, or context |
| Representation failure | Does the language fail to distinguish two phenomena? | Create a conceptual distinction before forcing an explanation |

This connects with `dynamic-incident-response-es`: a new IOC doesn't always imply compromise; it can be a novelty that requires context. A contradiction between telemetry and the case theory demands revising the model, not merely adding a label.

---

## 7. [READING] For agents, explaining also means changing the theory

### The explanation isn't always added onto an intact background

**[SOURCE]** In the book's final medical example, a new observation can be logically compatible with the theory but not explainable with high probability while certain statistical rules are kept. The solution requires revising the background theory and then adding the explanation (pp. 197–199).

**[READING]** An explanation isn't just "adding a cause." Sometimes the rule that made the observation impossible or too improbable has to be modified. This is a deep difference between a knowledge base that accumulates facts and one that learns.

### Local and global revision

**[SOURCE]** The book compares two strategies:

- **Global:** remove the entire formula that participates in the contradiction.
- **Local:** modify only the subcomponent that opened the contradiction, keeping the rest of the formula when possible.

The local strategy can preserve more information, but it isn't always equivalent to the global one, nor is it always more appropriate (pp. 188–196, 199–200).

**[APPLICATION]** For a research knowledge base, this offers a practical rule:

- if a compound claim fails on only one condition, don't automatically delete the whole claim;
- flag the conflicting component;
- keep the rest as a valid hypothesis or scope;
- record whether the repair is local, global, or conceptual.

### Language change

**[SOURCE]** When the contradiction comes from a single term mixing two senses, Aliseda proposes introducing a distinction in the vocabulary — for example, splitting two variants of the same predicate — and recomputing the explanations (pp. 193–195).

**[READING]** This is a way out of the false dichotomy "delete a datum or declare inconsistency." Sometimes the problem isn't in the facts but in the language forcing them to share a category.

**[APPLICATION]** In `investigaciones`, this justifies explicitly recording:

- the original term;
- the senses that were being mixed;
- the distinction introduced;
- what evidence enables the split;
- what conclusions stop being valid after separating the senses.

**[LIMIT]** The book acknowledges that conceptual change is a bigger problem and doesn't offer a complete theory for generating it. Formalizing new categories remains an open agenda.

---

## 8. Empirical progress: a theory also improves by what it can't explain

**[SOURCE]** Chapter 6, building on Kuipers' proposal, treats progress as an evaluation of a theory's successes, problems, and gaps. A better theory isn't only one that accumulates confirmations: it can also be one that reduces failures or covers the gaps of its predecessor (pp. 153–165).

**[READING]** This changes the criterion for progress. A system can improve even without producing more visible "hits," if it:

- states a limit explicitly beforehand;
- identifies a class of cases it didn't cover;
- distinguishes an actual failure of its own from an observation that's out of scope;
- preserves prior successes while repairing the model.

**[APPLICATION]** A research evaluation should have three separate columns:

| Outcome | Question |
|---|---|
| Success | What observations does it correctly explain? |
| Problem | What observations contradict or degrade the theory? |
| Gap | What observations remain unexplained, without being contradicted? |

Not conflating problem and gap is crucial: an absence of explanation isn't the same as a refutation.

This can enrich the incident-response repo's `registro-cobertura.md`: not just "chapter covered/not covered," but which claims ended up supported, which show tension, and which remain gaps.

---

## 9. Pragmatism: belief as a disposition to act

**[SOURCE]** In chapter 7, Aliseda connects abduction with Peirce's pragmatism. Doubt appears when a habitual expectation breaks; inquiry seeks to transform that doubt into a provisional belief that guides action. The meaning of an idea relates to its conceivable practical consequences, not to an isolated definition (pp. 167–177).

**[READING]** A hypothesis isn't valuable only for describing the past. It's also valuable for ordering what we would do next and what observation we expect if it's correct.

**[APPLICATION]** Every important hypothesis should end in an "operative consequence" section:

- if it were correct, what decision does it enable?
- what action would be premature?
- what datum changes the plan?
- what risk does acting as if it were true introduce?

This turns research into a system of revisable decisions, not an archive of retrospective explanations.

**[LIMIT]** Pragmatism doesn't turn usefulness into truth. A useful explanation can still be false; usefulness guides inquiry and testing, it doesn't replace the test.

---

## 10. Dynamic epistemology: explanation as a transition from doubt to belief

**[SOURCE]** In chapter 8, abduction is modeled as epistemic change. Novelty produces expansion; anomaly produces revision; both require preserving consistency and justifying the incorporated beliefs. Aliseda argues that a procedural model better represents the activity than a static list of postulates (pp. 179–200).

**[READING]** The relevant unit isn't "the knowledge base" as a frozen object, but a traceable transition:

```text
prior state
→ new observation
→ detected conflict or gap
→ revision operation
→ incorporated explanation
→ new state and justification
```

**[APPLICATION]** For agents, this suggests memory shouldn't store only the final state. It should store the epistemic delta: what changed, why, what was withdrawn, what remained open, and what evidence would justify going back.

### The warning about non-determination

**[SOURCE]** Revision operations are non-deterministic: different choices of formulas to withdraw can produce different explanations. Guiding the choice would require an entrenchment or priority relation — which beliefs are more central and which more sacrificeable — something the book leaves for future work (pp. 199–200).

**[APPLICATION]** An agent that doesn't expose that choice isn't neutral: it's imposing a hidden hierarchy. Every automatic revision should record:

- the alternatives considered;
- the priority used;
- what was preserved;
- what was sacrificed;
- why another compatible revision wasn't chosen.

---

## 11. The ideas that dialogue best with your repos

### With `dynamic-incident-response-es`

1. **Detecting isn't verifying.** The separation between observation and abductive explanation supports keeping `Detect` separate from `Verify and Triage`.
2. **Scope is an epistemological operation.** `Scope` isn't an administrative task: it redefines which hypotheses remain possible explanations.
3. **The action loop needs a hypothesis loop.** Containing or eradicating changes the state of the world; each change can turn an explanation into an anomaly or produce a novelty.
4. **Debrief as theory update.** Listing lessons isn't enough: you have to state which rule, assumption, or detection model changed.
5. **Coordination with decision-makers must carry uncertainty.** An operational decision should include the hypothesis's status, its scope, and its falsifier — not just a severity label.

### With `investigaciones`

1. **Peirce stops being only a philosophical framework.** Aliseda offers the technical bridge: `Θ`, `φ`, `α`, consistency, minimality, and revision operations.
2. **The provenance matrix can record transitions.** Adding an "epistemological operation" column — generation, expansion, contraction, revision, vocabulary change — would make visible how a claim travels.
3. **Semiotics and abduction shouldn't collapse into each other.** A log or a hash can be an authentic signal without the derived causal interpretation being correct.
4. **Graph theory can represent rivals.** A dependency graph shouldn't have only one winning path: it's worth keeping explanation branches, shared premises, and points of divergence.
5. **Forensic investigation needs states of non-determination.** When several explanations are consistent and there's no discriminating test, the honest output is "undetermined," not whichever has the better narrative.

---

## 12. What to read most carefully in the PDF

This is a selective path for reading the whole book without treating it as a linear manual.

### Stretch A — Changing the question

- **pp. 3–26:** history of the "logic of discovery," analysis/synthesis, Popper and Simon, and its replacement by generation/evaluation.
- **Question:** which part of the process you call "discovery" do you want to formalize: generating, selecting, testing, or revising?

### Stretch B — Fixing the vocabulary

- **pp. 27–51:** examples, Peirce, product/process, construction/selection, and abduction/induction.
- **Question:** does your system produce candidates, rank them, or do both without declaring it?

### Stretch C — Understanding the formal skeleton

- **pp. 53–94:** consequence, consistency, minimality, abductive explanation, and structural restrictions.
- **Question:** what makes an explanation non-trivial, and which premises get excluded for redundancy?

### Stretch D — Seeing the mechanism

- **pp. 95–134:** tableaux, computing abductions, atomic/conjunctive/disjunctive explanations, first order, and decidability limits.
- **Question:** what traces of the algorithm let you reconstruct a hypothesis's origin?

### Stretch E — Testing against scientific explanation

- **pp. 135–165:** Hempel, statistical explanation, specific minimality, and empirical progress.
- **Question:** what's the difference between a theory deriving a fact and explaining why that fact occurred?

### Stretch F — From hypothesis to system change

- **pp. 167–200:** pragmatism, doubt, expansion, revision, global/local contraction, and language change.
- **Question:** what gets modified when the observation doesn't fit: a datum, a rule, a category, or the whole theory?

---

## 13. What the book doesn't authorize you to claim

This section is deliberately restrictive.

- It doesn't authorize saying that all scientific creativity is algorithmic.
- It doesn't authorize equating abduction with Bayesian probability or with inference to the best explanation.
- It doesn't authorize calling an explanation "best" without declaring the selection criterion.
- It doesn't authorize calling a hypothesis confirmed just because it explains a fact.
- It doesn't authorize ignoring the background theory: an explanation out of context doesn't carry the same value.
- It doesn't authorize erasing rival hypotheses because one of them is narratively more elegant.
- It doesn't authorize assuming a revision has a unique outcome.
- It doesn't authorize generalizing the tableaux algorithms to all everyday, causal, or conceptual reasoning.
- It doesn't fully resolve the creation of new concepts.
- It doesn't offer a contemporary evaluation of generative systems, autonomous agents, or language models; those connections are later applications.

---

## 14. Derived research agenda

These questions are work proposals, not conclusions of the book.

1. **Rival hypotheses with provenance:** can a hypothesis tree be maintained where each branch keeps its premises, falsifiers, and testing cost?
2. **Local revision in incident response:** what part of a detection rule can be corrected without invalidating all its prior successes?
3. **Novelty versus anomaly in agents:** how do you distinguish an unforeseen datum from one that contradicts an explicit expectation?
4. **Vocabulary change:** what patterns indicate that two concepts were merged by the data schema rather than by the observed world?
5. **Auditable economy:** how do you prioritize tests by information value without hiding subjective preferences inside a score?
6. **Narrative outside the decision:** can a narrator explain a sealed hypothesis without altering its status, scope, or confidence?
7. **Memory as a revisable theory:** what format preserves not only the current belief but the reasons it was incorporated and the conditions for withdrawing it?
8. **Progress by gap reduction:** how do you measure that a new version of a system explains more classes of cases without inflating the false-positive rate?
9. **Non-determination as a first-class output:** what interface and what operational language does an organization need to accept "not yet determined" without turning it into a failure?
10. **Adversarial testing:** for each prioritized hypothesis, what benign or rival explanation has to survive before acting?

---

## 15. Reusable working template

```markdown
## Hypothesis record

### Observation
- What was observed:
- Source and timestamp:
- Why it's surprising relative to the current theory:

### Background theory
- Facts:
- Rules:
- Assumptions:
- Vocabulary and definitions:

### Candidate explanation
- Hypothesis:
- Type: novelty / anomaly / representation gap
- What it explains:
- What it doesn't explain:

### Rival explanations
1.
2.
3.

### Evaluation
- Consistent with the background theory: yes / no / unknown
- Minimality justification:
- Discriminating prediction:
- Cheapest falsification test:
- Economic reason to prioritize it:

### Epistemic status
- Suggested / plausible / corroborated / refuted / undetermined
- Scope:
- Confidence:
- Falsifier:

### Theory change
- No change / expansion / local contraction / global contraction / vocabulary revision
- What was preserved:
- What was withdrawn or weakened:
- Why this operation was selected:

### Operative consequence
- If acting on this hypothesis:
- Residual risk:
- Condition for re-entering the cycle:
```

---

## 16. Reading verdict

Aliseda's most reusable contribution isn't an isolated formula for "guessing causes." It's a research architecture: separating generation from selection, making consistency and minimality criteria explicit when the chosen abductive style requires them, keeping rival explanations visible while they're being evaluated, distinguishing novelty from anomaly, and modeling the incorporation of knowledge as a traceable revision of the background theory.

Her most important limit is equally productive: the formalism works best when the language, the rules, and the hypothesis space are already relatively fixed. When the problem demands inventing new categories, reinterpreting concepts, or choosing among explanations with the same support, the book offers no closed solution. That's where a research agenda of your own begins.

**Status of this curation:** complete reading of the extractable text of the 245-page PDF; the bibliographic selection was checked against the sections and pages cited. The applications to the repos are not claims by Aliseda and should be treated as design proposals, not empirical results.
