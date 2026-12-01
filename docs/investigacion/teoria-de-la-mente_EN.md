*[Español](teoria-de-la-mente.md) · English*

# Theory of mind for competitive intelligence and counterintelligence

**Project:** NIVEN — domain research, concept phase
**Document:** 01 of 02
**Date:** 2026-11-30
**Authorship:** research question, scope, and decisions by Anna Tchijova; prose by Claude (Anthropic). Same regime as the `investigaciones` repository.

---

## 0. Epistemic status and legend

Every relevant claim carries a double tag.

| Tag | Meaning |
|---|---|
| **A** | High confidence: in the cited primary source and verified in this session. |
| **M** | Medium confidence: secondary source, or primary source read only in abstract. |
| **B** | Low confidence: a conjecture that needs measuring before use. |
| **D** | Documented: the source states it. |
| **I** | This report's own inference: the application to NIVEN, not something the source claims. |

Reading rule: anything saying "for NIVEN" is **I** unless stated otherwise. None of these inferences has been measured against GRID data yet.

---

## 1. Research question

NIVEN's README frames the central question this way: given an observed pattern in an opponent, which competing explanations (real weakness, resource preservation, deliberate conditioning, noise) exist, and which can't be distinguished with the available evidence? It also poses the reverse question: what can an opponent infer about us from public data.

Phrased in theory-of-mind (ToM) terms, the two questions are:

1. **Intelligence (first-order ToM).** From observable behavior, infer the opponent's latent states: round objective, beliefs about our position, resource constraints, plan.
2. **Counterintelligence (second-order ToM).** Model what the opponent believes about us, and how much of our intent our behavior reveals before we execute it.

The report surveys the formal frameworks available for each question, what each contributes, and where it breaks. It closes with an inventory of derived components and a set of falsifiable hypotheses.

---

## 2. Operational definition

ToM is the capacity to represent others' mental states (desires, beliefs, intentions) to explain and predict behavior. The term comes from Premack and Woodruff (1978) [A, D; cited as the origin in Rabinowitz et al. 2018 and Strachan et al. 2024].

For NIVEN, a narrower, computable definition is more useful [I]:

> Given a generative model of how an agent chooses actions from latent states (goal, belief, resource), ToM is that model's inversion: the posterior distribution over latent states, conditioned on observed actions.

This definition has a design consequence. ToM splits into two auditable pieces: the **forward model** (how a team that wants X acts) and the **inversion procedure**. Both can be deterministic. Neither requires an LLM.

---

## 3. Framework map

| # | Framework | Question it answers | NIVEN piece |
|---|---|---|---|
| 3.1 | Bayesian ToM / inverse planning | What goal explains this trajectory? | Intelligence engine |
| 3.2 | Inverse reinforcement learning (IRL) | What preferences explain this policy? | Formal justification for ABSTAIN |
| 3.3 | Plan and goal recognition | Where are they headed, and since when is it noticeable? | Intelligence and counterintelligence |
| 3.4 | Level-k / cognitive hierarchy | How many reasoning steps does the opponent take? | Model's maximum depth |
| 3.5 | I-POMDP | How are nested beliefs represented? | Reference formalism |
| 3.6 | Higher-order ToM in agents | When is it worth modeling deeper? | Depth calibration |
| 3.7 | Opponent modeling (survey) | What methods exist, what assumptions do they carry? | Method catalog |
| 3.8 | Safe exploitation | How much to exploit without being exposed? | Recommendation output |
| 3.9 | Strategic teaching | Is the opponent conditioning us? | Conditioning hypothesis |
| 3.10 | Deception in path planning | How is the ability to deceive measured? | Counterintelligence |
| 3.11 | Legibility vs. predictability | How legible is our intent? | Counterintelligence |
| 3.12 | Reflexive control | How is another's decision induced? | Conceptual frame for conditioning |
| 3.13 | Minimax in field data | Does an opponent mix well, or is it exploitable? | Deterministic statistical test |
| 3.14 | Shared mental models | Does the team act as one agent or five? | Unit of analysis |
| 3.15 | Hanabi and cooperative ToM | How is intent inferred within one's own team? | Implicit communication |
| 3.16 | Learned ToM (ToMnet) | Can ToM be learned from data? | Alternative discarded for lack of volume |
| 3.17 | ToM in LLMs | Can an LLM do the inference? | Boundary on the LLM's role |

---

### 3.1 Bayesian ToM and inverse planning

**What it says [A, D].** Baker, Saxe, and Tenenbaum formalize action understanding as *inverse planning*. The observer assumes the agent plans approximately rationally and recovers its goals by inverting that model with Bayesian inference: combining the likelihood of the actions with a prior over mental states (Baker, Saxe, and Tenenbaum 2009, *Cognition* 113(3):329–349). Their experiments used animated agents moving through simple mazes, comparing models with different goal priors against human judgments. The later BToM model (Baker et al. 2017, *Nature Human Behaviour*) jointly infers beliefs, desires, and percepts, from how an agent moves through its local spatial environment and what it can see.

**Why it matters for NIVEN [I].** VALORANT is exactly that scenario: agents moving through a map with limited line of sight. What a player sees shapes what they believe, and what they believe shapes where they go. BToM is the framework closest to NIVEN's question, and it's generative: it produces likelihood-weighted hypotheses, not labels.

**Limit [I].** BToM assumes a reasonable forward model of "how a team that wants to go to B would act." In VALORANT that model is costly to build (routes, timings, utility). A minimum viable version can use route costs over a map-zone graph instead of continuous physics.

### 3.2 Inverse reinforcement learning: ambiguity is structural

**What it says [A, D].** Ng and Russell (2000) pose IRL as the problem of extracting a reward function from observed optimal behavior. They show the solution set contains many degenerate solutions, including the identically-zero reward. Skalse and Abate (2024) generalize this: there are usually multiple reward functions compatible with a policy, so reward is only *partially identifiable* and the problem carries a fundamental ambiguity. Inferring the reward also requires a behavior model, which can be misspecified.

**Why it matters for NIVEN [I].** This is the formal foundation for ABSTAIN. "Real weakness" and "resource preservation" are two distinct preference hypotheses that can generate exactly the same observable behavior. When that happens, the correct response isn't to pick the more likely one with an arbitrary threshold — it's to declare that the set of compatible hypotheses has more than one element. ABSTAIN stops being a defensive fallback and becomes the honest report of the observational equivalence class.

**Design consequence [I].** The engine should emit, alongside each verdict, the hypothesis *partition*: which are refuted, which survive, and whether the survivors are distinguishable with additional data (and which data). This makes ABSTAIN actionable: "A can't be distinguished from B with this data; it would be distinguishable by observing C."

### 3.3 Plan and goal recognition

**What it says [A, D].** Ramírez and Geffner (AAAI 2010) solve probabilistic plan recognition without a plan library, using off-the-shelf classical planners. The probability of a partial execution given a goal is defined by the *cost difference* between reaching the goal while satisfying the observations and reaching it without satisfying them. This yields a posterior distribution over goals. The assumption is that actions have deterministic effects and that both agent and observer know the initial state.

**Why it matters for NIVEN [I].** It offers a simple, auditable implementation of BToM for routes. On a map graph with travel costs, the cost difference between "reach A via the observed path" and "reach A via the optimal path" measures how much the observed trajectory supports hypothesis A. It's shortest-path arithmetic: computable in `Fraction` if costs are rational.

**Limit [I].** The complete-information assumption about the initial state doesn't hold in VALORANT, since each team is ignorant of the other's position. For intelligence (us observing the opponent's recording) this is mitigated, since the recording shows the full state. Modeling what the opponent *believed* at each moment, by contrast, requires reconstructing their visibility.

### 3.4 Level-k and cognitive hierarchy

**What it says [A, D].** In the cognitive hierarchy (Camerer, Ho, and Chong, *QJE* 2004), step-0 players choose at random and step-k players best-respond assuming others are distributed across steps 0 through k−1. The authors report the model fits experimental data and explains why equilibrium predicts well in some games and poorly in others. An average of 1.5 steps fits data across many games. Level-k models originate with Stahl and Wilson (1994–95) and Nagel (1995) [M, D; via Crawford].

**Warning from the literature itself [A, D].** Georganas, Healy, and Weber find that a subject's reasoning level isn't stable across game families. They conclude the level-k model is one heuristic among others, triggered in some strategic contexts and not in others.

**Why it matters for NIVEN [I].** It gives an explicit scale for model depth. "The opponent adapts to what we did last round" is level 1. "The opponent anticipates that we'll wait for their adaptation" is level 2. Georganas et al.'s warning implies the level shouldn't be assigned as a fixed team attribute, but estimated per context (map, side, economic situation) with explicit uncertainty.

### 3.5 I-POMDP: nested beliefs

**What it says [A, D].** Gmytrasiewicz and Doshi (*JAIR* 24, 2005) extend POMDPs to multi-agent settings by including models of other agents in the state space. Beliefs can include beliefs about others' beliefs, nested to arbitrary levels; the authors call these *interactive beliefs*. Since beliefs can nest infinitely, in general only approximate updates can be computed. The authors present the framework as a complement to the Nash-equilibrium approach, which may lack a unique solution.

**Why it matters for NIVEN [I].** It's the reference formalism for stating the problem precisely, not for solving it within a hackathon. It's useful for documentation: it makes explicit what NIVEN is approximating and what it's ignoring. An I-POMDP truncated to level 1 or 2, with a small discrete state space, is an honest specification of the engine.

### 3.6 Higher-order ToM: when it pays to go deeper

**What it says [A, D].** De Weerd, Verbrugge, and Verheij study, in simulation, agents with ToM of different orders in the negotiation game *Colored Trails*. In competition, first- and second-order agents negotiate better than lower-order ones, but no additional advantage is found at higher orders (*JAAMAS* 2017). A later paper shows the benefit of higher-order ToM depends heavily on how predictable the environment is: if the environment is very predictable, ToM adds little (*JAAMAS* 2022).

**Why it matters for NIVEN [I].** Two consequences follow:

- **Depth ceiling.** There's no evidence to justify modeling beyond second order. NIVEN can set that ceiling as a documented design decision, rather than presenting it as a limitation.
- **When ToM is worth it.** The value of modeling intentions grows with unpredictability. A very predictable opponent is exploited with frequency statistics, no ToM needed. ToM pays off against opponents who vary. NIVEN could first measure the opponent's predictability (entropy of their choices by context) and decide which model level to apply from that.

### 3.7 Opponent modeling: catalog and open problems

**What it says [A, D].** Albrecht and Stone (*Artificial Intelligence* 258, 2018) survey methods for an agent to model others. The families covered include policy reconstruction, graphical models, group modeling, implicit modeling, hypothesis testing over agent models, and safe model use. Open problems they list include policy reconstruction under partial observability, safe exploration, modeling behavior that changes, and autonomous model revision.

**Why it matters for NIVEN [I].** Two sections fit NIVEN almost without adaptation:

- *Hypothesis testing for agent models*: this is NIVEN's Peircean core written in multi-agent-AI vocabulary.
- *Modeling behavior that changes*: teams change players, patches, and map pools. A profile with no expiration date is a design error. Every hypothesis should carry the time window and patch of the data supporting it.

### 3.8 Safe exploitation

**What it says [A, D].** Ganzfried and Sandholm (EC 2012; *ACM TEAC* 2015) study strategies that exploit an opponent's weaknesses without losing the game-value guarantee, using a safety margin that accumulates based on match history. Later literature calls this risk the "teach-and-exploit" problem: the opponent fakes a weakness, you deviate to exploit it, and you end up exposed. Ganzfried (2022) further defines the ε-safe equilibrium.

**Why it matters for NIVEN [I].** It's the bridge between diagnosis and recommendation. If NIVEN detects an exploitable pattern, the next question is how much to deviate from the base plan to exploit it. Safe exploitation gives a rule: deviate in proportion to accumulated evidence, and never beyond what can be lost without dropping below the base value. For a hackathon, the qualitative concept suffices: every exploitation recommendation carries a "cost if the pattern was bait."

### 3.9 Strategic teaching: the conditioning hypothesis

**What it says [A, D].** Camerer, Ho, and Chong (*Journal of Economic Theory* 104, 2002) extend their EWA learning model to a mix of adaptive and sophisticated players. A sophisticated, forward-looking player can choose behaviors that "teach" the adaptive one, building a reputation. The authors present this as a learning-based explanation of reputation formation, an alternative to the standard type-based one.

**Why it matters for NIVEN [I].** It's the academic formalization of the README's "deliberate conditioning" hypothesis. It distinguishes two opponent types:

- **Adaptive:** reacts to what happened to it. Its pattern changes after a loss.
- **Sophisticated, forward-looking:** sustains a pattern so we learn it, and breaks it when it matters most.

The observable signature of the second type [B, needs measuring]: a stable pattern in low-value rounds, with breaks concentrated in high-value rounds (pistol rounds, match points, the round after a tactical timeout, the first full buy after an eco). This is testable: if pattern breaks are distributed uniformly across rounds, the conditioning hypothesis has no support. If they concentrate in the highest-value rounds, it does.

### 3.10 Deception in path planning

**What it says [A, D].** Masters and Sardiña (IJCAI 2017) formalize deception in path planning as finding a path that minimizes the probability of an observer identifying the destination before arrival. They introduce the *last deceptive point* (LDP), which, measured as the fraction of the path completed, allows ranking paths by their deceptive capacity. They distinguish two classic strategies: simulation (showing the false) and dissimulation (hiding the true).

**Why it matters for NIVEN [I].** It gives a direct metric for counterintelligence: *at what fraction of the round does our objective become identifiable to an observer?* If our B executes become identifiable at 30% of round time, we're legible. At 85%, the opponent plays blind until late. That fraction is a rational number, computable deterministically with the 3.3 recognizer applied to our own recordings.

### 3.11 Legibility vs. predictability

**What it says [A, D].** Dragan, Lee, and Srinivasa (HRI 2013) show predictability and legibility are distinct, often contradictory properties of movement. A predictable movement matches what an observer expects given the goal (goal-to-action inference). A legible movement conveys the goal (action-to-goal inference). Dragan's thesis (CMU 2015) extends this formalism to deception.

**Why it matters for NIVEN [I].** In collaborative robotics, legibility is desirable. In counterintelligence it's exactly what should be minimized toward the opponent and maximized toward teammates. This produces a measurable tension for a team: the clearer the plan is to the players themselves, the clearer it may be to an opponent watching the recording. NIVEN could report that *exposure index* without judging it — it's information for the coaching staff, not a defect.

### 3.12 Reflexive control

**What it says [M, D].** Vladimir Lefebvre developed, in the USSR, reflexive game theory and *reflexive control*: transmitting to an adversary the basis for their decision, so they "voluntarily" choose what benefits whoever controls them. His *Sketch of Reflexive Game Theory* (1998) presents itself as a theory aimed at predicting real choices rather than the optimal decision. There's a current mathematical line at the Institute of Control Sciences of the Russian Academy of Sciences (Novikov, Korepanov, and Chkhartishvili, review of reflexive models, arXiv 2018). De Goeij (*Parameters*, 2023) reviews it as a strategic-analysis tool.

**Why it matters for NIVEN [I].** It contributes vocabulary and a tradition distinct from the Anglo-American one, for the same idea as strategic teaching: the adversary doesn't just learn — they can be fed *designed* false premises. For NIVEN the contribution is conceptual: it separates "the opponent has a tendency" from "the opponent wants us to believe it has a tendency." The Novikov et al. literature is in Russian; it may be worth reviewing in the original. [B: the full text wasn't read in this session.]

### 3.13 Minimax in field data: a deterministic test

**What it says [A, D].** Palacios-Huerta (*Review of Economic Studies* 70, 2003) tests minimax-theorem implications with professional-football penalty kicks, a single-shot, zero-sum, two-player game. He finds two things consistent with equilibrium: win probabilities are statistically equal across strategies, and players' choices are serially independent. Walker and Wooders (*AER* 2001) did an analogous analysis with tennis serves [M, D].

**Why it matters for NIVEN [I].** This is probably the most directly implementable contribution in the entire report. It offers two "optimal mixing" tests over match data:

1. **Equal win rates across options.** If a team mixes well between attacking A, B, or mid, winning should be equally likely via any route. A significant difference indicates the team picks some option more or less than it should.
2. **Serial independence.** If round *t*'s choice predicts round *t+1*'s (e.g. "after losing on B, they go to A"), there's an exploitable regularity.

Both can be computed with exact statistics over counts (exact binomial or multinomial test, runs test) in rational arithmetic, with no floats in the decision path. With small samples, the natural result is "optimal mixing not rejected," which is a legitimate ABSTAIN, not a failure.

**Limit [I].** In VALORANT, site choice isn't a single shot: there are *defaults* that resolve late. When the site decision is "taken" needs defining (e.g. the first step past a 3.3 recognizer's threshold). That definition has to be documented, since it changes the results.

### 3.14 Shared mental models: the unit of analysis

**What it says [A, D].** Cannon-Bowers, Salas, and Converse (1993) propose that expert team performance is partly explained by *shared mental models* of the task and the team. When accurate, they let each member predict the others' needs and actions, coordinating implicitly. A study with 20 esports players (*Proc. ACM HCI*; year unverified) found that, to develop team cognition with strangers, players rely on their play experience and their understanding of how roles depend on each other.

**Why it matters for NIVEN [I].** It forces a decision on the unit of analysis. Is the opponent *one* agent with a team policy, or five agents with coordinated individual policies? The empirical answer is likely "both, in different phases of the round": a team plan at the start, individual decisions once contact breaks. Albrecht and Stone (3.7) treat group modeling as its own family. A testable consequence [B]: newly formed rosters (like the many new ones for the 2027 season) should show less implicit coordination and more legible individual behavior.

### 3.15 Hanabi: cooperative ToM

**What it says [A, D].** Bard et al. (*Artificial Intelligence* 280, 2020) propose Hanabi as an AI challenge because it combines purely cooperative play with imperfect information, and foregrounds reasoning about other agents' beliefs and intentions.

**Why it matters for NIVEN [I].** It's a reference for the cooperative side of the problem. In VALORANT, utility usage is also implicit communication between teammates: a smoke in a given spot tells the team "we're going this way." That same signal is observable by the opponent. Hanabi formalizes that an action can be both a move and a message.

### 3.16 Learned ToM: ToMnet

**What it says [A, D].** Rabinowitz et al. (ICML 2018) train a network, ToMnet, that uses meta-learning to build models of the agents it encounters purely from their behavior. It learns a strong prior over future behavior and, with few observations, refines predictions about each agent's traits and mental states. It beats classic tasks like Sally-Anne in simple grid worlds.

**Why it matters for NIVEN [I].** It's the learned alternative to BToM, and for now it's worth discarding for two reasons. Meta-learning needs large agent populations, and the hackathon dataset has 857 VALORANT series. The result is also an opaque model, which clashes with the requirement for sealed, reproducible verdicts. It's documented here as a considered and rejected alternative, with its reason.

### 3.17 ToM in language models: an open debate

**What it says [A, D].** The evidence is split:

- Kosinski (*PNAS*, 2024) evaluated 11 LLMs on 40 false-belief tasks, each with true-belief controls and inverted versions. He reports that the most recent models solve a substantial fraction of the tasks, comparable to 6-year-old children per prior studies.
- Strachan et al. (*Nature Human Behaviour* 8, 2024) compared GPT and LLaMA2 models against 1,907 people. GPT-4 performed at or above human level identifying indirect requests, false beliefs, and disorientation, but struggled with *faux pas*. The authors stress the need for systematic testing to avoid superficial comparisons.
- Ullman (2023) shows that small variations preserving ToM principles reverse published success results. He proposes that the null hypothesis for evaluating models' intuitive psychology should be skeptical, and that atypical failures should weigh more than average success rates.

**Why it matters for NIVEN [I].** Whatever side of the debate one takes, this supports the README's architecture: the LLM narrates already-computed results and does not infer mental states. Ullman's argument is the most relevant one for a forensic engine: if a trivial input change can flip a belief attribution, that attribution can't be a verdict. What an LLM can do is translate the hypothesis partition into coaching-staff language, with the verdict already sealed.

---

## 4. Synthesis: the README's four hypotheses against the literature

| README hypothesis | Framework that formalizes it | Proposed observable signature [I] | Refutation test [I] |
|---|---|---|---|
| **Real weakness** | Minimax (3.13), IRL (3.2) | Unequal win rate across options, sustained across time windows | Equal-rates not rejected, or inequality that disappears when conditioning on economy |
| **Resource preservation** | IRL with resources as a latent state (3.2) | The pattern appears only in certain economic states | The pattern persists with economy controlled for |
| **Deliberate conditioning** | Strategic teaching (3.9), reflexive control (3.12), safe exploitation (3.8) | Stable pattern in low-value rounds, breaks concentrated in high-value rounds | Breaks distributed uniformly across rounds |
| **Noise** | Null hypothesis of every test | Nothing survives the exact tests at the available sample size | (This is the default hypothesis: not refuted, rejected) |

The central ABSTAIN case [I]: when "real weakness" and "resource preservation" generate the same behavior in the sample (e.g. because the pattern was only observed in low-money rounds), the engine must not break the tie. It should report the equivalence class and the observation that would break it: "see this pattern in a full buy."

---

## 5. Inventory of derived components

Full list, no priority order or schedule. Each item states which framework it comes from and whether it can be deterministic.

**Intelligence engine**

1. **Per-map zone graph** with rational travel costs. The basis for 3.1, 3.3, and 3.10. Deterministic.
2. **Goal recognizer by cost difference** (Ramírez–Geffner over the graph). Produces a posterior over sites at each moment of the round. Deterministic if costs and the rationality parameter are rational.
3. **Optimal-mixing test** (equal win rates across options). Exact statistics over counts, in `Fraction`.
4. **Serial-independence test** (runs test or order-1 Markov transition vs. independence). Exact, in `Fraction`.
5. **Conditioning on economic state** for every test (eco, force, full buy, bonus). Separates weakness from resource preservation.
6. **High-value-round break detector** for the conditioning hypothesis. Concentration test over a round-value classification documented in advance.
7. **Predictability estimator** (entropy of choices by context) to decide which model level to apply, per de Weerd et al. 2022.
8. **Hypothesis partition** as the canonical output: refuted, surviving, distinguishable or not, and with what data they'd be distinguished.

**Counterintelligence engine**

9. **Own exposure index:** fraction of the round in which our objective crosses the identifiability threshold, from recognizer (2) applied to our own recordings. The Masters–Sardiña LDP metric, adapted.
10. **Own predictability fingerprint:** tests 3 and 4 applied to our own team. Answers "what pattern of ours would an opponent using NIVEN detect."
11. **Internal legibility vs. external exposure tension:** descriptive report, no verdict, from Dragan et al.

**Output and governance**

12. **Cost of exploiting** for each recommendation: how much is lost if the pattern was bait, following the safe-exploitation idea.
13. **Validity window per hypothesis:** patch, map pool, roster, and time window of the data supporting it.
14. **Documented depth ceiling** (second order), with de Weerd et al. 2017 as justification.
15. **Log of discarded alternatives** (ToMnet, LLM as inferrer) with their rationale, for the submission's methodology section.

---

## 6. Falsifiable hypotheses to test against GRID

All are **B** until measured.

- **H1.** Professional teams don't reject optimal site-mixing in attack when all economic states are pooled, but do reject it in some specific economic state.
  *Refutation:* non-rejection of optimal mixing in every economic state at the available power. In that case, report the power: it could be lack of sample, not absence of effect.
- **H2.** Serial independence of site choice is rejected more often after losing a round than after winning it. This would be a signature of adaptive behavior (3.9).
  *Refutation:* equal rejection rates in both cases.
- **H3.** Pattern breaks are not uniformly distributed across rounds; they concentrate in high-value rounds.
  *Refutation:* a uniform distribution of breaks across rounds. If that uniform distribution is observed with sufficient power, the conditioning hypothesis has no empirical support in this data and must be documented as falsified.
- **H4.** The exposure index (component 9) varies more across maps than across teams. If so, exposure depends more on geometry than on style.
  *Refutation:* variance across teams greater than across maps.
- **H5.** Teams with a new roster show a lower exposure index (they're identified sooner) than stable teams, from lower implicit coordination (3.14).
  *Refutation:* no difference, or a difference in the opposite direction.

---

## 7. KNOWN_LIMITATIONS

1. **This report's inferences haven't been measured.** Everything tagged **I** is a proposed translation of the literature into VALORANT terms. None of it has been verified against GRID data.
2. **Sources read at varying depth.** Most works were verified via abstract and official publication pages. The full text of Lefebvre, Novikov et al., and Walker and Wooders wasn't read.
3. **Ramírez–Geffner's complete-information assumption** doesn't hold for reconstructing what the opponent *believed*. It holds for what they *did*, as observed in the recording.
4. **Small samples.** With a few dozen rounds per team, map, side, and economic state, many exact tests won't have power. The expected result in many cases is ABSTAIN. That's correct, but it needs to be communicated well in the demo so it doesn't read as the system not working.
5. **Round-value classification (H3)** requires an *a priori* definition. If defined after looking at the data, the test is contaminated.
6. **The moment when the site is decided** (3.13) is a modeling decision with an effect on results. It has to be fixed and documented before measuring.
7. **Debate on ToM in LLMs.** This report takes no position on whether LLMs "have" ToM. It only concludes that, given Ullman's fragility evidence, they must not produce verdicts.
8. **The contents of the NIVEN repo's `docs/investigacion/` couldn't be read** during this session, due to a GitHub access limit. There may be overlap with existing material.

---

## 8. References

- Albrecht, S. V. and Stone, P. (2018). Autonomous agents modelling other agents: A comprehensive survey and open problems. *Artificial Intelligence*, 258, 66–95. https://arxiv.org/abs/1709.08071
- Baker, C. L., Saxe, R. and Tenenbaum, J. B. (2009). Action understanding as inverse planning. *Cognition*, 113(3), 329–349. https://doi.org/10.1016/j.cognition.2009.07.005
- Baker, C. L., Jara-Ettinger, J., Saxe, R. and Tenenbaum, J. B. (2017). Rational quantitative attribution of beliefs, desires and percepts in human mentalizing. *Nature Human Behaviour*, 1, 0064. https://cbmm.mit.edu/publications/rational-quantitative-attribution-beliefs-desires-and-percepts-human-mentalizing
- Bard, N. et al. (2020). The Hanabi challenge: A new frontier for AI research. *Artificial Intelligence*, 280, 103216. https://arxiv.org/abs/1902.00506
- Camerer, C. F., Ho, T.-H. and Chong, J.-K. (2002). Sophisticated experience-weighted attraction learning and strategic teaching in repeated games. *Journal of Economic Theory*, 104(1), 137–188. https://authors.library.caltech.edu/22058
- Camerer, C. F., Ho, T.-H. and Chong, J.-K. (2004). A cognitive hierarchy model of games. *Quarterly Journal of Economics*, 119(3), 861–898. https://econpapers.repec.org/RePEc:oup:qjecon:v:119:y:2004:i:3:p:861-898
- Cannon-Bowers, J. A., Salas, E. and Converse, S. (1993). Shared mental models in expert team decision making. In *Individual and Group Decision Making*. https://www.taylorfrancis.com/chapters/mono/10.4324/9780203772744-20
- De Goeij, M. W. (2023). Reflexive control: Influencing strategic behavior. *Parameters*, 53(4). https://press.armywarcollege.edu/parameters/vol53/iss4/14
- De Weerd, H., Verbrugge, R. and Verheij, B. (2017). Negotiating with other minds: the role of recursive theory of mind in negotiation with incomplete information. *JAAMAS*. https://link.springer.com/article/10.1007/s10458-015-9317-1
- De Weerd, H., Verbrugge, R. and Verheij, B. (2022). Higher-order theory of mind is especially useful in unpredictable negotiations. *JAAMAS*, 36(30). https://doi.org/10.1007/s10458-022-09558-6
- Dragan, A., Lee, K. and Srinivasa, S. (2013). Legibility and predictability of robot motion. *HRI '13*, 301–308. https://www.ri.cmu.edu/publications/legibility-and-predictability-of-robot-motion
- Dragan, A. (2015). *Legible Robot Motion Planning*. PhD thesis, CMU. https://kilthub.cmu.edu/articles/thesis/Legible_Robot_Motion_Planning/6720419
- Ganzfried, S. and Sandholm, T. (2015). Safe opponent exploitation. *ACM Transactions on Economics and Computation*, 3(2). (Conference version: EC 2012, 587–604.)
- Ganzfried, S. (2022). Safe equilibrium. https://arxiv.org/abs/2201.04266
- Georganas, S., Healy, P. J. and Weber, R. A. On the persistence of strategic sophistication. https://openaccess.city.ac.uk/id/eprint/12715/
- Gmytrasiewicz, P. J. and Doshi, P. (2005). A framework for sequential planning in multi-agent settings. *JAIR*, 24, 49–79. https://arxiv.org/abs/1109.2135
- Kosinski, M. (2024). Evaluating large language models in theory of mind tasks. *PNAS*, 121(45), e2405460121. https://doi.org/10.1073/pnas.2405460121
- Lefebvre, V. A. (1998). Sketch of reflexive game theory. https://web-archive.southampton.ac.uk/cogprints.org/741/
- Masters, P. and Sardiña, S. (2017). Deceptive path-planning. *IJCAI-17*, 4368–4375. https://doi.org/10.24963/ijcai.2017/610
- Ng, A. Y. and Russell, S. (2000). Algorithms for inverse reinforcement learning. *ICML*. https://aima.eecs.berkeley.edu/~russell/papers/ml00-irl.pdf
- Novikov, D., Korepanov, V. and Chkhartishvili, A. (2018). Reflexion in mathematical models of decision-making. https://arxiv.org/abs/1801.07121
- Palacios-Huerta, I. (2003). Professionals play minimax. *Review of Economic Studies*, 70(2), 395–415. https://doi.org/10.1111/1467-937X.00249
- Rabinowitz, N. C. et al. (2018). Machine theory of mind. *ICML*, PMLR 80, 4218–4227. https://proceedings.mlr.press/v80/rabinowitz18a.html
- Ramírez, M. and Geffner, H. (2010). Probabilistic plan recognition using off-the-shelf classical planners. *AAAI*, 1121–1126. https://doi.org/10.1609/aaai.v24i1.7745
- Skalse, J. and Abate, A. (2024). Partial identifiability and misspecification in inverse reinforcement learning. https://arxiv.org/abs/2411.15951
- Strachan, J. W. A. et al. (2024). Testing theory of mind in large language models and humans. *Nature Human Behaviour*, 8(7), 1285–1295. https://doi.org/10.1038/s41562-024-01882-z
- Study on team cognition in esports with 20 players. *Proc. ACM Hum.-Comput. Interact.* https://doi.org/10.1145/3449123 [M: title, authors, and year unverified; only the abstract was read.]
- Ullman, T. (2023). Large language models fail on trivial alterations to theory-of-mind tasks. https://arxiv.org/abs/2302.08399
- Walker, M. and Wooders, J. (2001). Minimax play at Wimbledon. *American Economic Review*, 91, 1521–1538. [M: cited via course material, not consulted directly.]
