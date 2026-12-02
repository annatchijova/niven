*English · [Español](f1-valorant-inteligencia-competitiva.md)*

# NIVEN: Formula 1 and VALORANT as problems of competitive intelligence

**Bilingual research report · 2 December 2026**
**Scope:** conceptual comparison for [NIVEN](https://github.com/annatchijova/niven), the Cloud9 × JetBrains hackathon project. This report describes proposed analyses, not features already implemented. The repository's [README](https://github.com/annatchijova/niven/blob/main/README.md) explicitly says the project is in its concept phase.

---

## 1. The comparison from first principles

If Formula 1 is familiar, think of esports as organized professional competition around a video game. VALORANT is the **game**; professional events are the **competitions**; Cloud9 is an **organization** with players, coaches and analysts. A match pits two teams of five against each other. Each round has attackers and defenders: attackers try to plant a device called the *Spike* and make it detonate; defenders prevent or defuse it. Before each round, teams buy weapons and abilities with limited credits. They switch sides after twelve rounds. Riot's [beginner guide](https://playvalorant.com/en-gb/news/announcements/beginners-guide/) explains these mechanics.

The parallel concerns professional decision making, not the physical experience of driving. Both domains involve an executing team, strategic staff, opponents who watch them, limited resources, governing rules and a history that affects the next decision. The [Cloud9 × JetBrains event](https://cloud9.devpost.com/) specifically asks for scouting tools that coaches can use before matches, offers official GRID esports data and permits a team's own scouting innovation within the VALORANT category.

| F1 concept | Useful VALORANT counterpart | Qualification |
|---|---|---|
| Constructor and pit wall | Organization, roster, coach and analyst | Comparable professional preparation; five players execute simultaneously. |
| Driver and car | Player, selected agent, weapons, abilities and team coordination | There is no single car and no one-to-one driver–agent mapping. |
| Circuit | Map | Both affect routes and positioning; VALORANT also has sites, sightlines and agent compositions. |
| Grand Prix weekend | Competitive series | Preparation is analogous; a series may contain several maps. |
| Lap | Round | Repeated observations are analogous; a round changes credits, available equipment, ultimates and score. |
| Strategist | Coach / analyst | NIVEN targets preparation between matches, subject to event rules. |
| Tyre and fuel state | Economy, ability availability, positions and survivability | Different resources with different replenishment rules. |
| Public timing versus private telemetry | VOD, event data, team knowledge | Recorded truth, player observation and analyst knowledge must be kept separate. |
| Qualifying | Some preparation and selection decisions | No public VALORANT session has the same information and incentive structure as Q1–Q3. |
| Pit stop | A decision to commit or pivot, metaphorically | No mid-round replenishment equivalent to a tyre change. |

**The transferable question:** an engineer observes a slow lap and considers car pace, fuel, tyres, traffic, test programme or concealed performance. A NIVEN analyst observes an early site concession and considers weakness, resource preservation, a retake plan, a trap or noise. Neither observation identifies its cause by itself.

## 2. What NIVEN is trying to do

The [NIVEN README](https://github.com/annatchijova/niven/blob/main/README.md) describes a proposed competitive intelligence platform for coaching staff. Its central question is **which competing explanations the evidence supports and which remain observationally indistinguishable**. Its counterintelligence question reverses the viewpoint: what could an opponent infer from our public match history? The proposed outputs show evidence for and against a hypothesis, confidence where justified and an explicit abstention where evidence underdetermines the answer. A language model, if used, would explain an already computed result. The repository states that no engine, pipeline or user interface has shipped yet.

Take its central example: a team gives up the same site early in successive rounds. Possibilities include a real weakness; a deliberate decision to conserve utility or play retake; a pattern meant to teach an opponent the wrong expectation; or a small-sample accident. Counting concessions cannot separate these accounts. We need observations for which the accounts make different predictions.

The F1 analogue is a set of slow FP2 runs. A team could be slow, carry more fuel, use a different compound, collect technical measurements, encounter traffic or conceal pace. [F1 strategy expert Bernie Collins](https://www.formula1.com/en/latest/article/essential-guide-how-to-read-bahrain-pre-season-testing-with-f1-strategy.2CkqwrzR0PSA013BRRnOQR.2CkqwrzR0PSA013BRRnOQR) notes that fuel load, compound, mass, engine mode, time and track conditions all affect test times. A time sheet alone cannot establish deception.

## 3. Information asymmetry has an observer

F1 competitors see timing, position, sectors, visible tyre choices and eventual stops. Teams have deeper information about their own cars and tyre models; outsiders estimate rival fuel and actual degradation indirectly. A stop is observable once it happens; the plan before the stop and the result of the unchosen option remain hidden.

In VALORANT, distinguish (a) what actually happened in the server, (b) what a player could see or hear at that moment, (c) what a broadcast or VOD showed and (d) what an event dataset records. NIVEN's [domain research note](https://github.com/annatchijova/niven/blob/main/docs/investigacion/dominio-hackathon-y-perfilamiento.md) **reports** GRID event, position, ability and economy fields, and a lack of direct sound, vision and communication fields. This report has not independently run the dataset. A complete recorded trajectory is not proof of what the opponent knew or communicated.

Thus "what did they do?", "what could the opponent infer then?" and "what can an analyst infer from a retrospective recording?" are distinct research questions. A spectator's omniscient map must not be substituted for a defender's in-round field of view.

## 4. Sandbagging, practice and qualifying

*Sandbagging* means deliberately understating apparent performance. The [official F1 glossary](https://www.formula1.com/en/latest/article/f1-glossary-p-t.GBhLQtpeu9b8LrK5VM0F1) associates it mainly with testing or practice, for example through higher weight or a conservative power setting. Running **less fuel** generally makes the car faster and can **inflate** apparent pace. Thus "Red Bull running light in FP2 to hide its pace" reverses the usual causal direction; it also names a particular team without evidence of a particular episode.

Qualifying is a different decision problem. A strong car may do only enough to advance from Q1 or Q2 and save a tyre set; [F1's 2026 qualifying report](https://www.formula1.com/en/latest/article/what-the-teams-said-qualifying-in-qatar-2026.4edXRsCozPVWBb7op3mc7S) describes such a case. That is resource and elimination-threshold management. In Q3, a slower lap can cost grid position. A late improvement need not indicate deception: tyres, track evolution, traffic, temperature and execution also change. For an accurate analogy, use **practice/preseason testing** for potential concealment and **Q1/Q2 tyre conservation** for saving resources.

In professional VALORANT, the cautious proposed counterpart is showing one version of a setup repeatedly while keeping another variant in reserve. It would be a research hypothesis, not a finding. Economy, opponent choices, composition, map geometry, retake preference and error can generate the same sequence. Intentionally losing valuable rounds to mislead a future opponent would often be expensive. Private scrims also have different incentives and are not automatically covered by NIVEN's public-data proposal.

### A costly action is not automatically a separating signal

In [Spence's signaling model](https://doi.org/10.2307/1882010), a signal can distinguish hidden types when its costs differ sufficiently across those types and a receiver updates and responds. A slow F1 lap is compatible with both a slow car and a fast car choosing to run slowly: by itself it can be a **pooling** observation. A very fast lap may be harder for a weak car to reproduce, yet low fuel or soft tyres can imitate part of the performance. The model needs a hidden type, a sender, a receiver, type-specific costs, beliefs and an observed response.

In VALORANT, using utility may cost credits, a charge or future tactical opportunity. Showing presence near a site may cost time, positioning or exposure. Either action may also have immediate tactical value independent of signaling. It is not necessarily *cheap talk*. The [Crawford–Sobel original paper](https://www.haverford.edu/sites/default/files/CrawfordSobel1982.pdf) studies strategic communication without direct signaling costs, and the [Akerlof original paper](https://academic.oup.com/qje/article/84/3/488/1896241) addresses quality uncertainty in a market; both supply useful questions, but neither establishes a sports team's motive from a visible pattern.

## 5. Undercut, overcut and the value of acting first

An [undercut](https://www.formula1.com/en/latest/article/f1-glossary-u-z.5JSlDsnyvYmbK0TCjTs7KB) means pitting before the car ahead to exploit fresher tyres while that car remains on older tyres. An [overcut](https://www.formula1.com/en/latest/article/f1-glossary-k-o.6g2hrWHA2pyxbXoe8FT9Db) means staying out when the rival stops first, then building an advantage before stopping later. Either depends on tyre degradation, warm-up, traffic, clean air, pit loss and neutralizations. [F1's analysis of the Singapore undercut](https://www.formula1.com/en/latest/article/jolyon-palmers-analysis-singapore-and-the-art-of-undercutting.1NgVyVsZnHTDEA9wi0s5lW) illustrates why the same choice has different value in different conditions.

The portable structure is **a commitment in a short decision window whose value depends on a partly hidden state and on the opponent's reaction**. VALORANT attackers might spend utility early to contest a site and pull defenders toward it, or preserve options and execute late after defenders have committed. This compares timing, optionality, pressure and response costs. A late rotation is not literally an overcut: no tyre change restores spent abilities mid-round.

**Invented F1 arithmetic example.** A trails B by 2.0 seconds. A pits first and gains 2.8 seconds on fresh tyres while B continues on old ones. If nothing else changes, A could emerge about 0.8 seconds ahead when B stops. If A instead loses 1.4 seconds in traffic, the margin becomes −0.6 seconds. The numbers illustrate dependence on an additional state, not an actual race or evidence that A knew the strategy would work.

**Invented VALORANT example.** Attackers show A presence and spend a smoke at 25 seconds; two defenders rotate from B. H1: a genuine A hit aborted by resistance. H2: a planned decoy to reach B. H3: flexible exploration. H4: coordination error. If a repeated pattern ends at B only after a visible defensive rotation, H2 becomes more plausible. We still need rounds in which defenders **did not** rotate. If the attackers spend expensive utility and arrive late at B even without a rotation, the decoy explanation weakens. Without perception data, NIVEN cannot assert that a defender saw the smoke and rotated *because* of it.

## 6. Theory of mind without mind reading

[Baker, Saxe and Tenenbaum's inverse planning model](https://dspace.mit.edu/entities/publication/2e23673d-f720-4720-98bc-6db894ba27e1) asks which goals might have generated observed actions under a model of approximate rational planning. NIVEN's [theory-of-mind research](https://github.com/annatchijova/niven/blob/main/docs/investigacion/teoria-de-la-mente.md) proposes a similar approach to site goals, routes and beliefs. In F1, an early stop may mean "pass the car ahead", "escape tyre degradation", "take advantage of traffic" or "respond to a safety car". In VALORANT, approaching A may mean a hit, reconnaissance, diversion or a still-open choice.

A common schema is `P(H_i | O, C) ∝ P(O | H_i, C) × P(H_i | C)`, where `O` is information **available to the relevant observer**, `C` is context and `H_i` is a candidate explanation. This is a structure for comparing hypotheses, not permission to invent probabilities. If likelihoods are uncalibrated or the data cannot separate H1 and H2, the output should be **ABSTAIN: both remain compatible**, with an explicit observation that would distinguish them.

Both domains also involve recursive anticipation. Level 0: we repeat a useful pattern. Level 1: the rival anticipates it. Level 2: we deliberately make the pattern visible to induce that anticipation, then vary it. These are strategic models, not evidence that any actual team thought in a literal "level 2" way. NIVEN can test observable patterns and responses; private intent requires stronger evidence.

## 7. Rival hypotheses and falsification

| Question | Rival explanations | Potential discriminating evidence | Abstention boundary |
|---|---|---|---|
| Slow FP2 run | Weak pace; fuel; tyre; technical programme; deliberate concealment | Repeated comparable runs; later race/qualifying pace; documented test programme | One slow lap cannot identify maximum pace or intention. |
| Early F1 pit stop | Undercut; unexpectedly worn tyres; cover rival; neutralization | Before/after gaps, exit traffic, tyre history, public team radio | A successful stop does not prove the initial dominant motive. |
| Early VALORANT site concession | Weakness; retake setup; saving resources; conditioning; noise | Compare map, side, composition and economy; inspect utility and retake outcomes | If only low-economy rounds exist, weakness and conservation may be observationally equivalent. |
| A presence, B finish | Aborted A hit; decoy; flexible plan; error | Commitment time, Spike position, utility spent, defensive response, non-rotation controls | Full trajectory does not reveal what each defender heard or believed. |
| Breaking a familiar pattern | Adaptation; saved plan; economy change; patch/roster change; chance | Predesignate high-value rounds, compare matched controls | Statistical concentration alone does not identify deception. |
| Our own early legibility | Exposed signal; forced composition; selection bias; rival scouting | Predictions using only information publicly available **at the time** | Retrospective predictability is not live opponent knowledge. |

A credible study preregisters its **unit of analysis** (round, map, series), the definition of "concede", when a site choice counts as committed, what "high value" means, matching criteria and evidence that would weaken each account. It separates model development from held-out evaluation; accounts for clustering by team and series rather than treating correlated rounds as independent trials; compares simple baselines; and reports sample size and uncertainty or power. Exact tests can help with small samples, but a failure to reject does **not** establish optimal mixing, absence of deception or equality. NIVEN's [research note](https://github.com/annatchijova/niven/blob/main/docs/investigacion/teoria-de-la-mente.md) proposes serial-independence and choice-distribution tests; in VALORANT their interpretation needs controls for side, map, economy, opponent, previous outcome and round phase. Site-specific win rates can differ even under sensible strategic mixing because teams select sites in different contexts.

### Proposed evidence-to-output contract

| Proposed output | Required observation | Present status |
|---|---|---|
| Hypothesis card, counterevidence, alternatives, ABSTAIN | Normalized events and explicit definitions | Conceptual in the README. |
| Round economy | Reliable reconstruction of credits, weapons and abilities | Project note reports no explicit GRID purchase event; deltas need validation. |
| Goal recognition / our exposure score | Positions, timestamps, map and opponent-visible signals | Proposed; player visibility is absent from reported fields. |
| Human review queue linking events to VOD | Match IDs and video-time alignment | Proposed, conditional on a usable alignment. |
| "They pretended to be weak" | Incentive evidence, distinguishing observations, ideally testimony | Not identifiable from pattern repetition alone. |

## 8. How I would use this in NIVEN's presentation

Use F1 to introduce the inference problem, then move quickly to an actual VALORANT example:

1. **One observation, five causes:** an apparently slow FP2 run; actual pace, fuel, compound, test programme or concealment.
2. **The tactical analogue:** five early site concessions, with economy, position and utility overlaid; two explanations still survive.
3. **The NIVEN answer:** "H1 and H2 remain viable; a comparable full-buy round could distinguish them," with evidence, counterevidence and observability stated.
4. **The reversed lens:** "If we can read them, what can they read about us?" Show the point at which our own plan becomes legible.

Suggested narration: **"A slow practice lap does not prove a slow car. An early site concession does not prove a weak defense. NIVEN tests rival explanations—and tells coaches what evidence would distinguish them."** This is suitable as a framing line for a slide, not a claim that the software can already make those determinations. The hackathon's [submission page](https://cloud9.devpost.com/) asks for a working project and a video of up to three minutes, so the eventual demo must show an implemented example rather than an analogy alone.

## 9. Assessment of Claude's comment

| Claim | Assessment |
|---|---|
| "Two actors with asymmetric information" | A useful **focal rivalry** model. F1 has several teams/cars; VALORANT has two teams but ten individual players. |
| "Public history studied by the rival" | Yes, with a vital distinction among public VOD, private scrim, private telemetry and licensed GRID data. |
| "Sandbagging in FP2 and qualifying" | FP2/testing is apt; Q1/Q2 resource management differs from deliberate concealment, especially compared with Q3. |
| "Red Bull running light in FP2 to hide pace" | Reversed fuel effect and unsupported team-specific attribution. |
| "Costly signal or cheap talk" | An excellent **research question**; the answer requires receiver, differential costs, credible alternatives and observed response. |
| "Undercut/overcut as BToM" | Useful example of hidden-state inference and strategic reaction; not BToM by itself and not a literal VALORANT pit-stop analogue. |
| "F1 will be clearer to a business jury" | Plausible communication hypothesis. Test it with someone unfamiliar with VALORANT instead of assuming universal F1 familiarity. |

**English conclusion.** The analogy works when it teaches a discipline of inference: a visible action can have several causes, and rivals may anticipate being watched. Its principal failure mode is promoting a communication metaphor into proof of intent. NIVEN's distinctive contribution would be to preserve rival explanations, identify missing observations, expose the cost of a wrong inference and give an honest **ABSTAIN** when the evidence cannot decide.

---

## Sources and evidence status

- **Project primary materials:** [NIVEN README](https://github.com/annatchijova/niven/blob/main/README.md); [research index](https://github.com/annatchijova/niven/blob/main/docs/investigacion/README.md); [concept mapping](https://github.com/annatchijova/niven/blob/main/docs/investigacion/mapeo-conceptos-investigaciones.md); [theory of mind](https://github.com/annatchijova/niven/blob/main/docs/investigacion/teoria-de-la-mente.md); [data and hackathon research](https://github.com/annatchijova/niven/blob/main/docs/investigacion/dominio-hackathon-y-perfilamiento.md). Research notes contain proposals and reported dataset facts, not evidence of shipped software; their model-authored findings require independent validation.
- **Official sporting/game sources:** [F1 terminology: sandbagging](https://www.formula1.com/en/latest/article/f1-glossary-p-t.GBhLQtpeu9b8LrK5VM0F1), [undercut](https://www.formula1.com/en/latest/article/f1-glossary-u-z.5JSlDsnyvYmbK0TCjTs7KB), [overcut](https://www.formula1.com/en/latest/article/f1-glossary-k-o.6g2hrWHA2pyxbXoe8FT9Db), [Bernie Collins on testing](https://www.formula1.com/en/latest/article/essential-guide-how-to-read-bahrain-pre-season-testing-with-f1-strategy.2CkqwrzR0PSA013BRRnOQR.2CkqwrzR0PSA013BRRnOQR), [F1 strategy on the undercut](https://www.formula1.com/en/latest/article/jolyon-palmers-analysis-singapore-and-the-art-of-undercutting.1NgVyVsZnHTDEA9wi0s5lW), [2026 qualifying report](https://www.formula1.com/en/latest/article/what-the-teams-said-qualifying-in-qatar-2026.4edXRsCozPVWBb7op3mc7S), [Riot's beginner guide](https://playvalorant.com/en-gb/news/announcements/beginners-guide/) and [Cloud9 × JetBrains Devpost](https://cloud9.devpost.com/).
- **Original research:** [Spence (1973), *Job Market Signaling*](https://doi.org/10.2307/1882010); [Akerlof (1970), *The Market for "Lemons"*](https://academic.oup.com/qje/article/84/3/488/1896241); [Crawford & Sobel (1982), *Strategic Information Transmission*](https://www.haverford.edu/sites/default/files/CrawfordSobel1982.pdf); [Baker, Saxe & Tenenbaum (2009), *Action Understanding as Inverse Planning*](https://dspace.mit.edu/entities/publication/2e23673d-f720-4720-98bc-6db894ba27e1). These frameworks are applied here **as hypotheses and formal analogies**, not empirical validation of NIVEN or of any named team's intentions.
- **Invented examples:** every number in the 2.0/2.8/1.4-second undercut illustration and every action in the A-to-B site example is constructed solely to make the logic testable. No F1 or VALORANT match was analysed for this report.
