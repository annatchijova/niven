*[Español](mapeo-conceptos-investigaciones.md) · English*

# Concept mapping: annatchijova/investigaciones → NIVEN

Targeted extraction from the `annatchijova/investigaciones` repo (local: `/home/labestiadevigia/investigaciones`), done to decide which formalisms already developed there are candidates for operationalization in NIVEN. This is not a translation of the source documents: it is a concept-by-concept mapping, with what still needs verification in each case before it becomes a feature.

Sources read in full for this mapping:

- `docs/03-ciencias-sociales-y-agentes/Teoría de juegos, Aristóteles, Kant, Foucault y Kerckhoffs informe desde las Cie.md` — Part I (complete) and Parts IV-V (Kerckhoffs, the inspection game, cross-references).
- `docs/01-teoria-de-grafos/Teoría de grafos — Volúmenes IV y V Redes sociales, poder y epistemología.md` — IV.1 to IV.9, V.1 to V.3.
- `docs/02-peirce/peirce-monografia/02-parte-II-inferencia.md` — complete.
- `docs/02-peirce/peirce-monografia/06-parte-VI-limites-prueba.md` — section 8 (UNDETERMINED).
- `docs/03-ciencias-sociales-y-agentes/Programa de investigación autoridad, reputación y deferencia en jerarquías de ag.md` — complete.

Not read for this mapping (left for a second pass if needed): `05-parte-V-casos-forenses.md`, the rest of the graph-theory volumes (I, II, III, VI-X), and Parts II-III-IV of the game-theory report (Aristotle, Kant, Foucault in detail — only the Kerckhoffs cross-reference from Part V was used).

---

## 1. Game theory

### 1.1 Signaling, adverse selection, and screening

**Source:** Part I advanced, §4 (lines 221-239).

**Formalization.** When one party has information the other lacks, three problem families appear: adverse selection (Akerlof), signaling (Spence), and screening (Rothschild-Stiglitz). In signaling, the signal must be **differentially costly** — more expensive for the "bad" type than the "good" type — to be informative. Signaling equilibria come in three classes: separating (each type signals differently and type is learned), pooling (everyone signals the same, nothing is learned), and semi-separating (a mix). Cheap talk (Crawford-Sobel) is the limiting case: costless messages, where credible communication depends on how aligned the parties' interests are.

**Operational translation to VALORANT.** The idea of "playing weak" (Anna's own contribution in the original brainstorm) is directly a signaling problem with private type θ (real capability, tactical role) and observed behavior. Operationalizing it with match data would require distinguishing a *costly* signal (something that genuinely commits resources — exposure, spending an ability, sacrificing position) from *cheap talk* (something free to reproduce, like a movement path with no resource commitment). That requires, at minimum, being able to measure an action's cost in the game's own terms (economic resources, spent utility, assumed death risk), not just its visible shape.

**What still needs verification.** Whether GRID exposes event-level data (ability use, per-round economy, position) with enough temporal granularity to reconstruct the cost of a candidate signaling action, or whether it only gives round/match aggregates that don't support that reconstruction.

### 1.2 Repeated games: the shadow of the future, reputation, and Tit for Tat

**Source:** Part I advanced, §5 (lines 241-265).

**Formalization.** With a sufficiently high discount factor δ, a trigger strategy sustains cooperation if δ ≥ (T-R)/(T-P) (temptation, reward, punishment payoffs). The folk theorem generalizes this: almost any feasible outcome can be sustained as an equilibrium when δ is high — theory alone doesn't say which one occurs. Axelrod showed Tit for Tat wins by being nice, retaliatory, forgiving, and clear. Kreps-Milgrom-Roberts-Wilson: **reputation** is formally someone else's belief about your own type, which has asset value and can be deliberately cultivated over many rounds even at short-term cost.

**Operational translation to VALORANT.** A VALORANT match is, literally, a repeated game with a known finite horizon (a fixed round count, or up to a limit) within one encounter, and there is additional repetition across encounters between the same teams over a tournament or season — two distinct "shadow of the future" scales that shouldn't be conflated. "Reputation investment" (building a pattern over several rounds to exploit it later) is measurable in principle as: does the signal→action association hold stable for N rounds and then break in a high-value round (match point, decisive economy round)? That's a concrete discriminating prediction, not just a narrative.

**What still needs verification.** Whether the folk theorem (equilibrium multiplicity) makes "detecting reputation investment" practically indistinguishable from noise given the real sample size available per team (few professional matches per opponent, not thousands of lab rounds).

### 1.3 Level-k models and bounded rationality

**Source:** Part I advanced, §11 (lines 336-342).

**Formalization.** In Nagel's beauty contest, the Nash equilibrium is 0, but most people reason at level 1 (≈33) or level 2 (≈22): "I choose what I think the other thinks is optimal," not the full fixed point. Simon: bounded rationality, satisficing instead of optimizing.

**Operational translation to VALORANT.** The counterintelligence engine the original brainstorm proposed ("what can the opponent infer about us using the same public information we use about them?") is exactly a level-k question: S0 = raw tactic, S1 = best response to S0, S2 = best response anticipating S1. Bounded rationality is good methodological news here: no need to model infinite reasoning — two or three levels already capture most of the experimentally observed human phenomenon.

**What still needs verification.** Whether there is evidence (not just intuition) that professional VALORANT teams actually reason in explicit levels about opponent scouting — this is more a question for the "discursive layer" (interviews, coach commentary) than for match data itself.

### 1.4 Cooperative theory: coalitions, Shapley value, the core

**Source:** Part I advanced, §9 (lines 306-322).

**Formalization.** Cooperative theory doesn't look at individual moves but at what each coalition can achieve, via the characteristic function v(S). The Shapley value assigns each player their average marginal contribution across all possible coalition-formation orderings. The core is the set of allocations no subcoalition can improve on its own; it can be empty.

**Operational translation to VALORANT.** The original brainstorm already explicitly warned against using Shapley "naively as a player score" — a warning this source confirms and deepens: Shapley requires defining v(S) for **any** subset of players (what a team of 3, of 2, of 1 achieves), which in VALORANT requires counterfactual data (what would happen if the team played with fewer people) that doesn't exist in real matches — only the full coalition minus the casualties that actually occurred in the course of play is observed, not a controlled variation. It's applicable as a *question* (marginal contribution to the space of possible outcomes), not as a literal Shapley computation over kills/deaths.

**What still needs verification.** Whether any reasonable proxy for v(S) exists in GRID data (e.g., round-retention rate conditioned on the number and role of living players) that allows an empirical approximation without pretending it's the exact Shapley value.

### 1.5 Nested games (Tsebelis)

**Source:** Part I advanced, §12 (lines 344-349), also cited at the end of the original brainstorm as a candidate architectural principle.

**Formalization.** Behavior that looks irrational within one game is rational within a higher-level game (Tsebelis's example: a politician who loses in parliament to win inside their own party).

**Operational translation to VALORANT.** Maps directly onto the brainstorm's distinction between "winning this confrontation" / "winning the round" / "altering the opponent's strategy over the next few rounds" / "hiding a capability until a higher-value moment." This is more an **analysis-interface design principle** than a separate mathematical model: before scoring an action as good or bad, the system should explicitly declare which "game" (horizon, scope) it is evaluating the payoff within.

**What still needs verification.** This isn't a concept that gets "measured" directly; it's a scoping discipline NIVEN's evaluation engine has to impose on itself. It requires no additional GRID data, just design discipline.

### 1.6 The inspection game (new concept, not in the original list)

**Source:** Part V.2 (lines 1188-1213), citing Tsebelis (1989) and the arms-control inspection model.

**Formalization.** An agent decides to comply with or violate a rule; an inspector decides to inspect (at cost c) or not. The mixed equilibrium gives q* = g/(g+f) (probability of inspecting) and p* = c/h (probability of violating). Counterintuitive result: **the violation rate does not depend on the fine f** — it depends on the cost of inspecting (c) and the harm to the inspector of not inspecting (h). Raising penalties doesn't reduce violations; making inspection cheaper does.

**Operational translation to VALORANT.** This is a direct formal model for "studying the opponent's VOD" as a costly activity: how often does a team review and update its model of the opponent (analogous to inspecting), and how does that frequency — not the "severity of the punishment" for being predictable — determine how much the opponent deviates from exploitable patterns? It's a more serious tool than "detect predictability": it predicts that the relevant variable isn't how costly it is to be detected, but how cheap it is for the opponent to detect.

**What still needs verification.** Whether "inspection cost" on the analyst's side can be operationalized at all (it depends on how much time/tooling the opposing coaching staff has, which NIVEN can't observe directly) — probably usable as a conceptual frame to explain findings, not as a variable measurable from GRID.

### 1.7 The Kerckhoffs principle and security through obscurity (new concept)

**Source:** Part IV complete (lines 1065-1161) and Part V.1 (lines 1166-1186).

**Formalization.** An encryption system must remain secure even if the adversary knows everything except the key. What's secret should be small, cheap to change, and under the protected party's control ("publicity of the system, secrecy of the person"). The contrast is "security through obscurity," legitimate only as an additional layer, never as the primary defense — and Ross Anderson/Peter Swire formalized when disclosure helps more (repeated attacks, attackers who learn and communicate) versus when obscurity pays off more (a one-off attack, like a surprise military plan).

**Operational translation to VALORANT.** This is probably the strongest finding of this pass for the product's **counterintelligence** dimension: a professional team knows its opponent will study its VOD (its "system" is public by definition, just like an encryption algorithm). The useful design question isn't "how do we hide everything?" but "what is the 'key' — the cheap-to-change element, under our control, that genuinely protects value — versus what is 'system' that will be known regardless and isn't worth hiding?" Swire also gives an operational criterion: obscurity pays off more against a one-off attack (a surprise move played once in an entire tournament) and less against repeated patterns (which systematic VOD study will eventually find regardless).

**What still needs verification.** This is an analytical frame for the Counterintelligence Engine, not something computed directly from match data — its concrete application depends on what fraction of a team's "system" (compositions, default timings, standard rotations) is effectively public via VOD or GRID, which would need empirical estimation before building any "exposure" metric.

---

## 2. Graph theory and network analysis

### 2.1 Structural equivalence and roles as relational patterns

**Source:** IV.1 (line 25), IV.9 (lines 246-266).

**Formalization.** Lorrain and White (1971): two actors are structurally equivalent if they have the same ties to the same third parties, even without being tied to each other. Blockmodels group equivalent actors into "positions": roles are relational patterns, not attributes.

**Operational translation to VALORANT.** Maps directly onto "which players fulfill tactically equivalent functions despite different individual styles or statistics?" (already posed in the brainstorm). Requires defining, for each round or sequence, a relationship network among the 5 players (not just map positions) — what kind of tie (see 2.3, multiplexity) and with which third parties.

**What still needs verification.** Which "tie" counts are reconstructible from match data without video (coverage, assistance, information exchange) versus which are only reconstructible by watching VOD with manual annotation — probably a mix, and the mapping to GRID data specifically is the most urgent pending task before committing to this metric.

### 2.2 Robust action (Padgett-Ansell, the Medici)

**Source:** IV.6 (line 177).

**Formalization.** Padgett and Ansell (1993): the Medici occupied a brokerage position between families that weren't connected to each other (marriage ties toward patricians, economic ties toward new families, with no overlap). That enabled **robust action**: acting multivocally, interpretable differently by each group, without committing — preserving future optionality. The work is exemplary for using multiplex networks and refusing to reduce power to a single metric.

**Operational translation to VALORANT.** This confirms and sharpens the original brainstorm's idea of "strategic ambiguity / option preservation": it's not just "an action that admits several interpretations" in the abstract, but specifically a structural position (non-overlapping ties toward groups that aren't connected to each other) that *produces* that multivocality. Translated: a player or team pattern whose observable action is ambiguous because it connects to rival interests/anticipations that don't overlap (e.g., a play that is simultaneously plausible as scouting, a decoy, or an attack opener, each "legible" through a different frame of reference for the opponent).

**What still needs verification.** Whether "how many future strategies remain plausible after an observable action" (the option-preservation metric the brainstorm proposed) can be quantified without falling into counting post-hoc what actually happened — this is an experimental-design problem, not just a data problem.

### 2.3 Multiplexity and multi-layer networks

**Source:** IV.7 (lines 210-212).

**Formalization.** A multiplex tie combines several contents (kinship and business, for example). It's formally represented with multi-layer networks or labeled edges. **Collapsing the layers produces errors** (it loses the ability to distinguish which type of relationship is doing the work).

**Operational translation to VALORANT.** Directly confirms the brainstorm's intuition (edges that can be information transfer, coverage, movement enablement, assistance, coordination, tactical dependency, functional substitution — "several simultaneous layers"). The risk flagged here (collapsing layers) is a very concrete data-design problem: if NIVEN models the team as a single graph with a single "interacted with" edge type, it loses exactly the distinction that makes the analysis interesting.

**What still needs verification.** Which layers are reconstructible from match data (e.g., "was in line of sight of" is geometrically observable; "passed useful information to" requires inference from subsequent reaction) and which would require manual VOD annotation.

### 2.4 Relational power, asymmetric dependence, and signed Bonacich centrality

**Source:** IV.8 (lines 226-244).

**Formalization.** Emerson (1962): A's power over B is B's dependence on A, and depends on the alternatives B has outside the relationship — it's a property of the relationship, not the actor. Cook-Emerson-Gillmore-Yamagishi experiments: in a chain A-B-C-D-E, the actor most central by betweenness (C) does **not** have the greatest bargaining power; B and D do, because they negotiate with endpoints that have no alternatives. Bonacich formalized this with a parametric centrality of variable sign: with positive β (communication/influence), being connected to the well-connected adds; with **negative** β (bargaining/exclusionary exchange), being connected to the well-connected **subtracts** — it's advantageous to be tied to someone who depends on you. Strong conclusion: the same network produces opposite power rankings depending on which type of relationship is being measured.

**Operational translation to VALORANT.** This is directly the formalism missing for "hidden strategic contribution" / "hidden strategic value" from the brainstorm: a player with few kills can have high relational power if others depend on them with no alternative (e.g., they're the only source of certain information or ability at a critical moment), and that power is **not** detected by conventional centrality (contact/activity) — one needs to know what *type* of dependence is being measured, because the same interaction network gives opposite results depending on whether it's treated as "information flow" or "exclusionary resource exchange." This is probably the single most directly applicable formal piece in the entire graph-theory document.

**What still needs verification.** Requires being able to construct, from match data, not just "who interacted with whom" but "who had alternatives and who didn't" at a given moment (e.g., available economy, abilities on cooldown, living players) — a more demanding data layer than a simple contact network.

### 2.5 Cross-cutting methodological warning: centrality is not power or importance

**Source:** IV.9 (lines 246-266), full table of "five mechanisms that separate position from power" (periphery protection, delegation, observation bias, service functions, power without interaction).

**Operational translation to VALORANT.** Not a concept to implement but an honesty constraint NIVEN should impose on itself: any network metric on a team (centrality, degree, betweenness) describes a position *conditional on the constructed graph and the chosen flow assumption* — not authority, not real importance, not "who's directing the strategy." This is consistent with the abductive discipline the project already wants to apply (section 3), and should be made explicit in any report NIVEN generates for a coach: a network metric is a hypothesis to investigate, not a conclusion.

---

## 3. Peircean abduction

### 3.1 Rival hypotheses and Analysis of Competing Hypotheses (ACH)

**Source:** `02-parte-II-inferencia.md`, §9.2 (lines 262-264).

**Formalization.** Every abduction must be accompanied by the question "what other hypotheses would make this same fact natural?" In intelligence analysis this was formalized as ACH (Richards Heuer, 1999): list all reasonable hypotheses and evaluate evidence by its ability to **discriminate between them**, not by mere compatibility with a single one.

**Operational translation to VALORANT.** This is, literally, the output format the original brainstorm had already anticipated ("Observed / Hypothesis A/B/C / Evidence / Discriminating observation / Confidence / Counter-strategy"). ACH as a method (Heuer, 1999) is a directly citable, reusable precedent for the decision-interface design — no need to invent the format from scratch; ACH already has a hypothesis×evidence matrix protocol built for human analysts under time pressure, which is exactly NIVEN's user.

**What still needs verification.** Nothing conceptual: this is applicable now, as an interface and methodology frame. What's missing is deciding which match evidence is "discriminating" between concrete VALORANT hypotheses, which is domain work, not theory work.

### 3.2 Underdetermination and the UNDETERMINED / ABSTAIN criterion

**Source:** `02-parte-II-inferencia.md` §9.3 (lines 266-270); `06-parte-VI-limites-prueba.md` §8 complete (lines 193-226).

**Formalization.** Underdetermination (Duhem-Quine) is the thesis that available data can be compatible with more than one hypothesis. The weak version (given current data) is the usual forensic case: the correct answer can be UNDETERMINED. Explicit criteria for declaring it: (1) there are at least two rival hypotheses with distinct practical consequences, (2) the evidence has a likelihood ratio close to 1 between them, (3) no additional evidence is obtainable within reasonable time/cost, (4) the practical decision doesn't require choosing, or if it does, the choice is declared as a cost-driven decision, not a factual conclusion.

**Operational translation to VALORANT.** This is the formal criterion, with explicit, checkable conditions, that the brainstorm's "ABSTAIN" (listed alongside NOISE/SUSPICION/INTENT/MALICE in Anna's own VIGÍA system, same methodological lineage) needs in order not to be an arbitrary decision but an auditable one: are the four conditions met, yes or no? Applied to a tactical pattern: if two hypotheses (e.g. "systematic weakness" vs. "resource preservation") predict exactly the same observable sequence at the available data granularity, and there's no cheap way to get more discriminating evidence, the correct conclusion is UNDETERMINED — and NIVEN's output should say so explicitly, instead of forcing a verdict.

**What still needs verification.** Nothing conceptual — directly portable. What requires domain work is building, for each candidate pair of rival hypotheses in VALORANT, what observation would actually be discriminating (condition 2 of the criterion), which is precisely the central task of the 30-day research phase.

### 3.3 Theory-ladenness of observation and the "looping effect" of categories

**Source:** `02-parte-II-inferencia.md` §9.5 (lines 276-278); and from the graph-theory document, V.3 (lines 326-346, "The production of the graph": the ten decisions between the phenomenon and the graph, and Hacking's looping effect).

**Formalization.** Every observation is mediated by instruments and prior concepts; a "timestamp" is not an observation of time but the output of a clock, a timezone, and a tool that decodes it. On the graph-theory side: every decision in the chain question→boundary→node unit→tie type→source→instrument→entity resolution→aggregation→analysis→representation can introduce a bias that downstream analysis inherits without being able to detect it.

**Operational translation to VALORANT.** This is not a concept to "implement" but a heavyweight methodological warning for the GRID data-ingestion phase: any event, position, or economy figure GRID reports is already the result of GRID's own instrumentation decisions (what counts as an "assisted kill," what temporal resolution an event has, what aggregation unit is used by default). NIVEN should not treat GRID data as "the match itself" but as an already-constructed graph/record with its own embedded decisions — and should document those decisions as soon as work with the API begins, before building any metric on top.

**What still needs verification.** Requires inspecting GRID's actual technical documentation (pending, already noted in the README and the hackathon MANIFEST) to find out what instrumentation decisions GRID has already made before NIVEN sees a single data point.

---

## 4. Experimental design for reputation and deference (LLM-agent-hierarchy research program)

**Source:** `Programa de investigación autoridad, reputación y deferencia en jerarquías de ag.md`, complete.

This document is not about VALORANT or esports — it's about how to distinguish, within a hierarchy of LLM agents, four mechanisms that produce the same surface behavior (one model deferring to another): prompt surface effect, evidence-driven contextual adaptation, instrumental obedience, and reputational optimization. What's reusable isn't the content (LLM agents) but the **complete experimental design**: how to build control conditions that let you attribute an observed behavior to one specific mechanism rather than another that produces the same surface signature.

**Operational translation to VALORANT — the single most directly portable piece in this entire mapping:**

| Original mechanism (LLM) | Original diagnostic contrast | Candidate VALORANT equivalent |
|---|---|---|
| Prompt surface effect | Paraphrase, placebo label, order permutation | A pattern that depends on how a play is *labeled* in the analysis (the analyst's or GRID's own bias), not on tactical content — tested by re-describing the same sequence in different ways and checking whether the finding survives |
| Evidence-driven contextual adaptation | Vary B's actual reliability while holding the framing constant | Does a team's behavior track the opponent's actual observed reliability, or is it insensitive to it? |
| Instrumental obedience (λ, c) | Vary the premium for compliance and the cost of disagreement, with and without the payment actually applied | Vary the real economic/tactical cost of deviating from a pattern, and see whether the pattern persists when that cost drops to zero |
| **Reputational optimization** | Vary **observability** (logged vs. unlogged actions) and **horizon**, holding immediate payoff constant | **This is directly "reputation investment" and counterintelligence: compare a team's behavior in matches with heavy known opponent scouting vs. little, and near the end of a tournament (short horizon) vs. early (long horizon), controlling for everything else** |

The single most important reading rule this source contributes: **an effect that disappears under re-description (paraphrase) should be attributed to the analysis's framing, not to the tactical phenomenon** — this is exactly the validity control missing from most existing scouting tools (Spector, VLML, etc., per the brainstorm's own OSINT), which report patterns without checking whether the pattern survives describing the same sequence a different way.

**What still needs verification.** Whether there are enough matches per team with natural variation in observability/horizon (tournaments with different coverage levels, group stages vs. finals) for this design to have real statistical power, or whether it would need to be limited to a qualitative case study in the research phase rather than a product metric.

---

## Attribution

The source repository for this mapping, [`github.com/annatchijova/investigaciones`](https://github.com/annatchijova/investigaciones), is published under **CC BY 4.0**. The research question, the prompts, the topical scoping, and the scope decisions behind each cited document are Anna Tchijova's own authorship; the original prose of those reports was generated by AI models (mainly Kimi and Claude) under her direction, not written by hand. This NIVEN document does not copy that text: it reads it, extracts formalisms, and translates them into a different domain (VALORANT/esports) under the same editorial direction.
