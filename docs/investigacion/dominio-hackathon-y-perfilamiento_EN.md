*[Español](dominio-hackathon-y-perfilamiento.md) · English*

# VALORANT: the game, actors, roles, and profiling for NIVEN

**Project:** NIVEN — domain research, concept phase
**Document:** 02 of 02
**Date:** 2026-11-30
**Authorship:** research question, scope, and decisions by Anna Tchijova; prose by Claude (Anthropic).

---

## 0. Epistemic status and legend

Same legend as document 01.

| Tag | Meaning |
|---|---|
| **A** | High confidence: primary source or several agreeing secondary sources, verified in this session. |
| **M** | Medium confidence: a single secondary source, or general knowledge not verified in this session. |
| **B** | Low confidence: conjecture. |
| **D** | Documented in the source. |
| **I** | This report's own inference. |

**Currency warning.** VALORANT changes with every patch: agents, weapons, map pool. Every game fact in this document holds as of the stated date and must be re-verified before submission.

---

## 1. The hackathon, only what constrains design

### 1.1 Category

NIVEN targets **Category 1 (VAL/GC): VALORANT Tactical Scouting, Utility Placement & Operator Profiler**. It's a scouting and tactical-intelligence tool for professional VALORANT and Game Changers coaching staff. It offers three paths: (a) a placement- and ability-use analysis engine, (b) an Operator-tendency/sniper profiler, or (c) an original professional-grade scouting idea [A, D]. NIVEN fits (c), with room to incorporate (a) and (b) as modules.

### 1.2 Dates and requirements

- **Deadline:** January 12, 2027, 11:00 AM PST [A, D].
- **Technical requirement:** the application must work and use at least one JetBrains tool [A, D].
- **Submission:** a public repository with an open-source license at the root, an accessible demo, a description of the JetBrains tools used, a methodology write-up, and a public video up to 3 minutes long [A, D]. Including the `.idea`, `.junie`, or `.air` folders in the commit is recommended [A, D].
- **Optional extra prize:** "Best AI-Powered Workflow Story" — a case study or video on how AI or JetBrains tools shaped development [A, D]. [I] Multi-model work with cross-auditing fits this format well, as long as it routes through Junie or JetBrains Air.

### 1.3 Evaluation criteria

There are five [A, D]: technical implementation, design (a complete product, not a proof of concept), potential impact (a real problem for a real audience), idea quality (originality), and presentation (the video showing the project end to end).

### 1.4 Jury

The jury has eight people from Cloud9 and five from JetBrains [A, D]. Cloud9's includes the CEO, the League of Legends head coach, the assistant general manager, a software engineering manager, an AI engineer, and business/partnerships/events staff [A, D].

[I] The published list doesn't include anyone from VALORANT's own coaching staff. If that holds, the video has to explain the tactical problem to people who may not play VALORANT at a professional level. "Idea quality" and "presentation" carry more weight than usual for such a technical tool.

### 1.5 Data: usage rules that can't be broken

The GRID data in the *starter* repository **can only be used for the hackathon project and during the hackathon**. It cannot be redistributed, uploaded to the project's repository (even if private), or used commercially. The starter's README prohibits this explicitly [A, D].

[I] Consequences for NIVEN:

- A `.gitignore` entry for the data path from the first commit, plus a CI check that fails if any `.jsonl.zst` file shows up in the tree.
- The public demo can't serve raw data. It can serve derived verdicts, but it's worth reading the full official rule before publishing even aggregated results.
- Synthetic test data has to be generated, not cut from the real data.

### 1.6 Precedent: what won the first edition

The first edition (December 2025 to February 2026) had four categories: all-around coach assistant, automatic scouting-report generator, LoL draft assistant, and mini-game [A, D].

- **Scouting generator (winner): Spector.** On-map play visualization, site and plant heatmaps, pattern detection such as *lurkers*, map-veto support, ability-usage pattern tracking, and 2D round replay [A, D]. Predictive analysis of how the opponent will play was listed as a future goal, not a shipped feature [A, D]. The product had no LLM functionality [A, D].
- **Coach assistant (winner): C9 StratOS.** The core was a per-map coaching report: summarized data sent to Gemini, which generated the report [A, D]. It had known issues with the heatmap, with points falling outside the map boundaries [A, D].
- Other first-edition entries: VORACLE, ValoML, TiltScope, and C9 Gameplan, all scouting, prediction, or simulation tools [M, D].

[I] **Differentiation.** The previous winners answer "what is the opponent doing" (heatmaps, frequencies, LLM-generated summaries). None answers "why, and whether the explanations can be told apart," nor "what are we revealing ourselves." That's the gap NIVEN fills. Also, the "LLM produces the report" path already won once. Repeating it doesn't add originality. Inverting it (deterministic core, LLM as narrator only) is itself a design argument that can be presented to the jury.

---

## 2. Cloud9 context: why it matters now

### 2.1 VCT and the 2027 season

- Riot moved to an open format for 2027. International leagues dropped from 10 to 8 partner teams, 32 total [A, D].
- **Cloud9 was not selected as a partner for 2027–2028** [A, D]. It had been a partner since 2023 [A, D]. It stated it's still competing and "isn't going anywhere" [A, D].
- At the Americas, EMEA, and Pacific Kickoffs, 12 teams play: 8 partners and 4 arriving via open qualifiers [A, D]. After Kickoff, results are the only path to Cups, Masters, and Champions [A, D].
- Cloud9's 2026 season was poor: it didn't reach playoffs in any Americas stage and didn't play international events [M, D]. It fell in the Stage 2 play-in to BESTIA, a second-division team [A, D].
- **2027 roster:** on November 7, 2026, Cloud9 completed a new roster. FireBallOps is the only player kept from the 2026 roster; alym, Derrek, nightz, and GLYPH join [A, D]. It plays as a guest in the Americas Kickoff qualifying stage [A, D].

[I] **Reading for NIVEN.** In an open circuit, Cloud9 will face many new or lightly documented opponents, with few matches in GRID. A tool that needs a lot of opponent history performs poorly in that scenario. A tool that states precisely *what can and can't be concluded from the little data there is* (with ABSTAIN as a first-class output) answers exactly Cloud9's 2027 problem. That's the impact argument for the "real problem, real audience" criterion.

[I] The same holds for counterintelligence: with an entirely new roster, Cloud9 doesn't yet have public patterns. Measuring what its first matches start to reveal has immediate value.

### 2.2 Game Changers

- Game Changers is VALORANT's official circuit for women and other marginalized genders [A, D].
- Cloud9 took on Ghost Gaming GC's roster and debuted under its colors on July 13, 2026, in the North America Stage 2 [A, D]. That roster's best prior result was a third-place finish in North America Stage 1 2025 [A, D].
- The 2026 world championship was played in São Paulo and won by **KRÜ Blaze**, an Argentine team, 3-2 over Gentle Mates GC. It was the first international title for a Latin American organization in the circuit [A, D].
- Starting in 2027, the Game Changers final is integrated into VALORANT Champions, in Austin [A, D].
- In 2027, a non-partner team that qualifies for the Game Changers championship receives an additional $100,000 incentive [A, D].

[I] The starter's GRID data covers Game Changers 2025 and 2026 in almost every region [A, D]. It's the most recent part of the dataset, and the one that directly includes "Cloud9 GC."

---

## 3. The game

### 3.1 Basic structure

General knowledge, **[M]** unless otherwise stated:

- Five versus five. One team attacks, one defends.
- Attackers try to plant the spike (the bomb) at one of the map's sites and protect it until it explodes. Defenders try to prevent the plant or defuse it.
- A round is won by eliminating the opposing team, by spike detonation, or by defusing it. If time runs out with no plant, defenders win.
- The map is won by the first team to reach 13 rounds. Teams switch sides after 12 rounds. At 12-12, overtime is played and won by a margin of two.
- Professional series are best-of-3 or best-of-5 maps, with a veto process where each team bans and picks maps.

### 3.2 Economy

The base economy numbers haven't changed since launch [A, D; several agreeing sources, verified against patch 13.06]:

| Item | Credits |
|---|---|
| Start of each half (pistol round) | 800 |
| Round won | 3,000 |
| Round lost, first consecutive | 1,900 |
| Round lost, second consecutive | 2,400 |
| Round lost, third consecutive or more | 2,900 |
| Elimination | 200 |
| Spike plant (to each attacker, win or lose) | 300 |
| Maximum carryable | 9,000 |

- A player who survives a lost round without having planted (attacker) or after the explosion (defender) receives a flat 1,000 instead of the loss bonus [M, D].
- The loss-streak counter resets on winning a round [A, D].

[I] **Why this is central to NIVEN.** Economy is the only "resources" latent state GRID exposes nearly directly: team money and per-player inventory [A, D]. It's the variable that lets "weakness" be separated from "resource preservation" (document 01, §4). It's also the basis for classifying rounds by value (document 01, H3).

### 3.3 Relevant weapons

- **Operator:** a 4,700-credit sniper rifle, the most expensive weapon in the game [A, D]. One-shot kills to the body at any range: 150 body damage against 150 max HP with heavy shield [A, D]. Fire rate of 0.6 rounds per second, over 1.5 seconds between shots, so missing a shot is heavily punished [M, D]. Riot described it as the hardest tactical challenge to counter, demanding strategic planning and smart utility usage [A, D, patch 1.09 notes].
- **Outlaw:** a 2,400-credit sniper rifle, a cheap Operator alternative [M, D].
- **Marshal:** a 950-credit sniper rifle [M, D].
- **Bandit:** a new 600-credit sidearm, the first secondary weapon added since launch. Arrived with the 2026 season [A, D].

[I] The Operator concentrates three things that matter to NIVEN: a large, observable economic decision (buy it or not), a location (which angle it holds), and an effect on the opponent, who has to spend utility to neutralize it. An Operator profiler is intelligence on a single high-influence piece. The hackathon's blueprint (b) points exactly there.

### 3.4 Agents and roles

- There are four roles: **Duelist, Initiator, Controller, and Sentinel** [A, D].
  - *Duelists*: designed to win individual engagements and enter first.
  - *Initiators*: gather information and set up the entry (recon, flashes, stuns).
  - *Controllers*: cut sightlines with smokes and control space.
  - *Sentinels*: hold zones, guard flanks, and delay the opponent's advance.
- Agent count: 29 as of mid-2026, the latest being Miks (March 2026) [A, D]. An October 2026 source counts 30 (9 duelists, 7 initiators, 7 controllers, 7 sentinels) [M, D; agent #30 not verified].
- Each agent has three own abilities and one ultimate [M, D].
- The practical rule is one duelist, one initiator, one controller, and one sentinel, plus a fifth depending on the map [M, D]. Double controller or double initiator is common in professional play [M, D].
- **Champions 2026 meta (Shanghai):** Omen was the most-picked agent, with a 62.74% pick rate, appearing in the five most-played compositions. Neon was the tournament's standout duelist, and Chamber reappeared [A, D].

[I] For NIVEN, the role defines what can be inferred about each player. A controller's utility reveals the team's intent (where they cut vision, where they want to enter). A sentinel's reveals defensive structure and confidence in each site. That's why the starter's ability supplement (position and look direction on each use) [A, D] is the richest source of intent signal.

### 3.5 Maps

- The competitive pool always has seven maps and rotates every act [A, D]. The rotation affects Competitive, Premier, and professional play (VCT) [A, D].
- 2026 rotations [A, D]: in Act 1, Breeze entered and Sunset left. In Act 2, Fracture and Lotus returned, Abyss and Corrode left. In Act 3, Bind left and Ascent returned; that change happened mid-Stage-1, so teams had fewer official reps on Ascent.
- **Summit** is a new 2026 map: two sites, three lanes, and three walls that can be brought down (at A, at B, and mid), permanently altering the map during the round [A, D]. It was the most-picked map at Champions 2026 [A, D].
- October 2026 Act 6 map pool: Haven, Lotus, Summit, Sunset, Abyss, Corrode, and Bind [M, D; single source].

[I] **Design consequence.** The starter's data spans 2025 and 2026, across at least six different map pools. Every hypothesis has to carry its map and patch. Aggregating across patches can produce false patterns, because the game changed. Summit, moreover, breaks the static-map assumption of the path recognizer (document 01, §3.3): the zone graph changes when a wall comes down. For the first version it's reasonable to either exclude it or handle it with a graph conditioned on wall state, documenting the decision.

### 3.6 Anatomy of a round as a sequential game with incomplete information

**[M]** description of common tactical vocabulary, **[I]** correspondence with GRID observability.

| Phase | Decision | Hidden from opponent | What GRID records |
|---|---|---|---|
| Buy | How much to spend: full buy, force, eco, bonus | Exact purchase composition | Team money and per-player inventory; no buy event [A, D] |
| Setup (defense) | Site distribution: standard, stack, retake | Positions | `{x, y}` position of each player [A, D] |
| Default (attack) | Map control without committing to a site | Final site | Positions and abilities used |
| Information | Initiator usage, lurking | What each team knows | Ability use with position and look direction (supplement) [A, D] |
| Execute or rotate | Committing to a site, or rotating | Timing and site | Sequence of positions and kills |
| Post-plant / retake | Crossfire positions, utility use | Defenders' location | Plant, defuse, and explosion events [A, D] |

[I] This is the BToM scenario (document 01, §3.1): agents moving through a space with partial visibility, deciding under incomplete information. The practical difference is that NIVEN works with the complete recording after the fact. For intelligence, that's enough. Modeling what each team *believed* requires reconstructing visibility, which GRID doesn't give directly.

---

## 4. Human actors and team roles

### 4.1 Player roles

Common usage vocabulary, **[M]**:

- **IGL** (in-game leader): calls plays in real time. On Cloud9 2026, this was Zellsis [A, D].
- **Entry:** the first into the site, almost always a duelist.
- **Lurker:** plays away from the group to cut rotations or flank.
- **Anchor:** the defender holding a site alone or with little help.
- **Operator player:** often its own role, not always tied to a fixed agent.
- **Flex:** switches role depending on the map. At Champions 2026, one player played 14 different agents across the four roles [A, D].

[I] Tactical role and agent role don't necessarily coincide. A useful profile separates the two: which agent they play and what function they fulfill in the round (e.g., first to die, last to rotate, or who plays farthest from the group most rounds).

### 4.2 Coaching staff

- The analyst's job varies a lot from team to team. It tends to cover what the coach or IGL can't see or doesn't master [A, D, interview with a VALORANT analyst].
- A former analyst sums it up: the goal is to understand the opponent and leave the team ready to beat them [M, D].
- VOD review is central to the technical work [M, D].
- Today, professional analysis tools lean on scrim and match recordings (e.g., Augment for scrims) [M, D]. The VALORANT client's replay system is limited to a player's own matches and doesn't cover professional matches [M, D].

[I] NIVEN's real user is the analyst or coach, not the player. The output has to fit into their prep workflow: a pre-series report stating what can be asserted, what can't, and what to look at in the VOD to resolve what was left ABSTAIN. This last point is a concrete contribution: NIVEN can point to *which specific rounds to watch* to break a hypothesis tie.

---

## 5. GRID starter data

### 5.1 What's there

- **VALORANT:** 857 series and 2,078 maps. Covers VCT Americas 2025 (Kickoff, Stage 1, Stage 2), Masters Toronto 2025, and Game Changers 2025–2026 in North America, Brazil, LATAM, EMEA, Japan, Korea, SEA, Pacific, and Oceania, plus the 2025 Game Changers championship [A, D].
- **Format:** one `.jsonl.zst` file per series. Each line is an envelope with `id`, `occurredAt` (UTC, milliseconds), `sequenceNumber`, and a list of events. Each event includes `seriesState`, `seriesStateDelta`, and `includesFullState` [A, D].
- **VALORANT events:** ability use, damage and kills; round and freezetime start/end; plant, defuse, and detonation; item pickup and drop; ultimate-orb capture; series and map events [A, D].
- **State:** at team level, side, score, kills, and money. At player level, agent, kills, deaths, inventory, abilities, position, alive status, and current HP. At map level, boundaries (`map.bounds`) and draft actions [A, D].
- **Positions:** `{x, y}` in centimeters [A, D].
- **Ability supplement:** on each use, the player's 3D position, look direction, and velocity, interpolated from samples taken roughly five times per second [A, D].

### 5.2 What's missing or broken

- **No purchase-event schema** for VALORANT [A, D]. Purchases are inferred from inventory and money deltas.
- **Low sampling in VCT Americas 2025:** positions are sampled once per second instead of five [A, D].
- **Reverted events:** a `!` before the action reverts a prior event. Abandoned maps stay in the stream until a `series-!started-game` [A, D]. The replay has to process reversals.
- **Gaps:** some series lack a map or the `team-won-series` event. Series `2855902` is invalidated [A, D].
- **Names:** teams can change names mid-series, and two teams can share a name. Must identify by ID [A, D].
- **Size:** the full repository weighs about 1.4GB. Uncompressed VALORANT data is about 160GB, so it has to be processed in streaming [A, D].
- **No audio, vision, or comms** [I, by absence from the documented schema]. What each player knew at each moment has to be reconstructed.

### 5.3 Prior projects and known issues

- Coordinate calibration to the map image was Spector's biggest obstacle [A, D].
- C9 StratOS reported heatmap points falling outside the map boundaries [A, D] and about 5GB of data per series [A, D].

[I] `map.bounds` is in the map state. Using it to normalize, and validating that every position falls within bounds as an automated test, avoids the mistake two prior projects made.

---

## 6. Riot's policy: where the line is

- VALORANT's public developer API policy lists scouting — defined as viewing an opponent's stats before a match starts — as a **non-approved use case** [A, D]. It also prohibits real-time overlays that change a player's behavior during a match. Approved tools inform through reflection, learning, and between-match coaching [A, D].
- Integrity rules include not removing gameplay decisions (important decisions can be highlighted and multiple options offered) and not de-anonymizing players [A, D].

[I] **Reading.** That prohibition sits in the public API policy, which covers ranked match data. The hackathon uses GRID's professional esports data, the VCT's official data provider, and Category 1 explicitly asks for a scouting tool. No conflict appears to exist. Even so, it's worth:

- Not using Riot's public API for anything in NIVEN.
- Presenting NIVEN as a **between-match preparation** tool, never for live use.
- Documenting explicitly that it doesn't de-anonymize anyone and only uses public player names from professional broadcasts.
- If the "offer options instead of removing decisions" idea is used, having the recommendation output (document 01, component 12) present alternatives with their cost, not an order.

This is **[B]** as a legal reading: I'm not a lawyer and didn't read the hackathon's full official rules. Worth confirming on the Official Rules page or Cloud9's Discord before submission.

---

## 7. Profiling: what can be profiled with this data

**[I]** classification by GRID observability. "Direct" means a field or event; "derived," that it's computed; "reconstructed," that it requires a model with assumptions.

### 7.1 Per player

| Trait | Observability | Comment |
|---|---|---|
| Agent pool by map and side | Direct | Base of every profile |
| Setup position (defense) | Derived | Cluster positions at end of freezetime |
| Tendency toward early duels (first kill or first death) | Derived | Order of kill events |
| Operator usage: angle, reload timing, buy by economic state | Derived | Blueprint (b). Inventory and position |
| Ability pattern: where, when, and look direction on each use | Direct (supplement) | Blueprint (a) |
| Tactical role: lurker, entry, anchor | Derived | Distance to team centroid, death order |
| What the player knew when deciding | Reconstructed | Requires a visibility model. High cost |

### 7.2 Per team

| Trait | Observability | Comment |
|---|---|---|
| Attack-site preference by economy | Derived | Document 01, tests 3 and 5 |
| Serial independence of choices | Derived | Document 01, test 4 |
| Execution timing (fraction of round) | Derived | Distribution of plant times |
| Defense style: stack or retake | Derived | Number of defenders per site at end of setup |
| Own exposure index | Reconstructed | Document 01, component 9. Requires the path recognizer |
| Pattern breaks in high-value rounds | Derived | Document 01, H3 |
| Draft and map veto | Direct (`draftActions`) | Basis for predicting the veto |

### 7.3 What shouldn't be profiled

[I] Individual players' psychological traits ("chokes under pressure," "tilts"). Not observable in GRID, inferred from results with a lot of noise, and, if published about people identified by name, can be unfair to them. A first-edition project, TiltScope, went in that direction [M, D, from the name and description]. NIVEN can differentiate itself explicitly: it profiles decisions and team patterns, not individuals' emotional states.

---

## 8. Inventory of what NIVEN can offer

Full list, no priority order. Each item includes the jury criterion it favors and the main risk [I].

| # | Offering | Favored criterion | Main risk |
|---|---|---|---|
| 1 | **Hypothesis partition with actionable ABSTAIN** ("A can't be distinguished from B; it would be distinguishable by seeing C"). NIVEN's core | Idea quality | Looking like it "detects nothing" in the demo |
| 2 | **List of rounds to review in the VOD** to resolve each ABSTAIN | Impact, design | Needs a good link to timestamps or events |
| 3 | **Exact optimal-mixing and serial-independence tests**, by map, side, and economy | Technical implementation | Low power with few series |
| 4 | **Operator profiler**: buy rate by economic state, held angles, opponent reaction (utility spent against the Operator) | Fits blueprint (b) | Small per-player sample |
| 5 | **Utility engine as an intent signal**: which ability, where, and facing where, as evidence of a target site | Fits blueprint (a) | Coordinate calibration |
| 6 | **Own exposure index (counterintelligence)**: at what fraction of a round our site becomes identifiable | Idea quality, impact for Cloud9's new roster | Depends on the path recognizer, the most expensive piece |
| 7 | **Own predictability fingerprint**: item 3's tests applied to Cloud9 or Cloud9 GC | Direct impact for the client | Needs careful presentation to Cloud9's jury |
| 8 | **Conditioning detector**: breaks concentrated in high-value rounds | Idea quality | Round classification must be fixed before looking at the data |
| 9 | **Validity window per hypothesis** by patch, map pool, and roster | Design (a serious product) | No technical risk; it's discipline |
| 10 | **Sealed verdicts with SHA-256 and canonical JSON**, reproducible by the jury | Technical implementation | Explaining it in 10 seconds of video |
| 11 | **LLM narrator with no authority**, translating the partition into coaching-staff language | Presentation | Jury confusing it with "LLM generates the report" projects |
| 12 | **Game Changers mode**: the same analyses over the 2025–2026 GC circuit, the dataset's most recent part, including Cloud9 GC | Impact, covers the full VAL/GC category | Different patterns by region |
| 13 | **Automated map-boundary test** with `map.bounds` | Design | None |
| 14 | **Multi-model workflow story with cross-auditing** for the extra prize | "AI-Powered Workflow Story" prize | Has to route through Junie or JetBrains Air to qualify |

---

## 9. Open questions to resolve before designing

These can't be answered without looking at the data or the rules, and they change the design.

1. ~~How many rounds per team, map, side, and economic state are there in practice?~~ **Resolved empirically, see §9.1.**
2. What coverage does Cloud9 GC have in the data? If good, the Game Changers mode could be the demo's main case.
3. ~~Can purchases be reconstructed accurately from inventory and money deltas?~~ **Resolved empirically, see §9.1 — the question was framed wrong.**
4. Do the official rules allow showing derived results from GRID data in the public demo, such as per-team verdict tables?
5. Does the replay need to process reversals (`!`) from day one, or can series that have them be filtered out?

### 9.1 Empirical check against the real data (2026-12-08)

The GRID starter (`stl-hackathon-2026-grid-starter`) was cloned outside the NIVEN repo, in `../hackathon-data/`, per the starter's own README license rule (it can't live inside the project repo, not even privately). Confidence **A** for what follows: measured against the actual files, not the README.

**Question 1 — round volume per team/map/side.** `meta/teams.csv` lists Cloud9 (`team_id=79`, VCT Americas) with 19 series and Cloud9 GC (`team_id=3429`) with 9 series, 2026-07-13 to 2026-09-02. Joining `meta/games.csv` on those two IDs: **28 series, 66 maps played**, evenly split by side (33 as attacker, 33 as defender). By map: Lotus 20, Haven 12, Pearl 8, Ascent 4, Icebox 4, and the rest (Fracture, Abyss, Split, Corrode, Summit, Bind, Sunset) between 1 and 3. **Conclusion:** only Lotus has enough volume for exact tests to have any power once cut by side and economic state; the other maps fall into ABSTAIN almost by design with this sample. Level 1 has to set this as a constraint, not a demo surprise.

**Question 3 — purchase reconstruction.** It was framed wrong: no inventory-diffing is needed at all. Confirmed by reading the full state (`includesFullState`) of real rounds (series `2748746`) that each player already carries `money`, `loadoutValue`, and `netWorth` directly in their per-round state — GRID already computes the value of what was bought, not just available cash. Also confirmed, by an exhaustive event-type count on that series, that `player-purchased-item` **does not exist** for VALORANT (it does for LoL). Document 01's economy variable (§4) is directly available, no inference needed, and cheaper to implement than this document assumed in §1.5 and in the §3.6 table.

**What stays the same:** the `.gitignore` and the CI check keeping any `.jsonl.zst` out of the repo tree (§1.5) are still needed exactly as planned; this only changes one component's difficulty, not the license rule.

### 9.2 Pooling across patches: what was checked and what wasn't (2026-12-09; updated 2026-12-11)

This document warns in §3.5 that "aggregating across patches can produce false patterns, because the game changed." In the current database, Lotus has 14 patches (`10.00`-`13.05`), Haven 15 (`10.03`-`13.04`), and Split 8 (`10.05`-`13.02`), with 1 to 12 games per patch. The reproducible script [`scripts/check_patch_pooling.py`](../../scripts/check_patch_pooling.py) compares the `10.x` and `13.x` groups; it does not rerun the hypothesis engines per patch.

- **Outer coordinate range.** `niven.engine.zones` classifies Lotus on `y` and Haven/Split on `x`. The script compares minima and maxima on that axis; the two windows overlap on all three maps:

  | Map (axis) | `10.x` | `13.x` | Absolute endpoint differences |
  |---|---:|---:|---:|
  | Lotus (`y`) | `[-5455.324, 6513.538]` | `[-5455.322, 6513.538]` | `(0.002, 0.000)` |
  | Haven (`x`) | `[-3057.471, 7356.292]` | `[-3057.450, 7356.292]` | `(0.021, 0.000)` |
  | Split (`x`) | `[-2485.320, 8257.987]` | `[-2498.361, 8257.979]` | `(13.042, 0.009)` |

  The outer-range check returns `PASS` for all three maps because the observed intervals overlap. Lotus's endpoints match when rounded to three decimal places, but are not identical in the data (the minimum differs by `0.002` units); Split has the largest endpoint difference at `13.042` units. This describes only the outer support in this sample: it does not check internal cluster gaps or establish that every zone boundary is stable.

- **Plant time and the "early" threshold.** `scripts/check_patch_pooling.py` calculates `plant_occurred_at - live_start_at` for plants with usable positions and timestamps. It compares medians and maxima, a row-level Monte Carlo permutation (20,000 iterations, seed `20261211`), and an exact permutation of series medians:

  | Map | `10.x`: plants / series | Median; max (s) | `13.x`: plants / series | Median; max (s) | Row / series `p` | Status |
  |---|---:|---:|---:|---:|---:|---|
  | Lotus | `194 / 14` | `49.5025; 98.653` | `118 / 7` | `45.6565; 96.653` | `0.2700 / 0.9046` | `PASS` |
  | Haven | `152 / 10` | `46.9340; 96.124` | `56 / 4` | `51.6130; 97.521` | `0.6137 / 0.7852` | `PASS` |
  | Split | `34 / 2` | `63.6880; 96.182` | `54 / 4` | `47.9285; 101.655` | `0.1159 / 0.1333` | `WARN` |

  `PASS` means these tests did not detect a shift at `p < 0.05` and each group contains at least three series; `WARN` means a group has fewer than three series or the row- and series-level permutations disagree; `FAIL` means the exact series-level permutation gives `p < 0.05`. These states are not an equivalence test and do not show that the game clock did not change. Split is `WARN`: it has only two early and four late series, and team composition differs between the windows. The `p`-values are exploratory diagnostics, not causal attribution to the patch.

  The earlier Lotus note recorded medians of `49.97s` and `45.97s` but did not record the method that produced them. This script returns `49.5025s` and `45.6565s` under the explicit calculation above; these are not presented as an exact reproduction of the historical values.

**What this does NOT verify:** that each cluster's internal boundary is unchanged across patches; that tactical meta (agents, site preferences, or teams) did not shift; or that the `54s`/`58s` thresholds remain valid for future patches. The windows are observational and confound patch with team composition; in particular, Split's `WARN` cannot establish either that the clock changed or that it stayed the same.

---

## 10. KNOWN_LIMITATIONS

1. **Volatility.** Agents, maps, and weapons change with every patch. The game facts in this document hold as of November 30, 2026.
2. **Game rules from general knowledge.** Round/half/overtime structure (§3.1) and tactical vocabulary (§3.6 and §4.1) are described from general knowledge, unverified in this session. Marked **M**.
3. **Agent count.** Agent #30, mentioned by an October 2026 source, wasn't verified by name.
4. **Act 6 map pool** confirmed by a single source.
5. **Riot's policy.** The reading in §6 is an interpretation, not legal opinion.
6. **Partial data access, since 2026-12-08.** §9.1 was measured against the real GRID files for Cloud9 and Cloud9 GC (28 series). The rest of the document, except what §9.1 cites, is still unmeasured against the files; schema descriptions for other teams or for LoL still come from the starter's README.
7. **No access to the NIVEN repo's `docs/investigacion/` contents** during this session. There may be overlap.
8. **First-edition projects:** Spector's and C9 StratOS's Devpost pages were read. The rest were only seen in search-result descriptions.

---

## 11. References

**Hackathon and data**
- Cloud9 x JetBrains: Sky's The Limit Hackathon 2026 (Devpost). https://cloud9.devpost.com/
- GRID starter repository. https://github.com/cloud9esports/stl-hackathon-2026-grid-starter
- JetBrains Blog (2026-04-16). Sky's the Limit Hackathon: 180 projects connecting developers and esports. https://blog.jetbrains.com/blog/2026/04/16/sky-s-the-limit-hackathon-180-projects-connecting-developers-and-esports/
- JetBrains Blog (2025-12-09). Sky's the Limit: The Cloud9 × JetBrains global hackathon is live. https://blog.jetbrains.com/blog/2025/12/09/sky-s-the-limit-the-cloud9-jetbrains-global-hackathon-is-live/
- Spector (Devpost). https://devpost.com/software/spector-a-valorant-and-league-of-legends-scouting-tool
- C9 StratOS (Devpost). https://devpost.com/software/c9-stratos

**Cloud9 and VCT**
- Sheep Esports: Cloud9's VCT Americas 2026 roster. https://www.sheepesports.com/articles/valorant-cloud9-completed-vct-americas-2026-roster/en
- THESPIKE.GG: Cloud9 loses its 2027 partner spot. https://www.thespike.gg/valorant/news/cloud9-loses-vct-partnership-spot-for-2027-season/9054
- THESPIKE.GG: Cloud9's 2027 roster. https://www.thespike.gg/valorant/news/cloud9-unveils-its-valorant-roster-for-the-vct-2027-season/9201
- games.gg: Cloud9 adds alym, Derrek, and nightz. https://games.gg/news/cloud9-valorant-2027-roster-alym-derrek-nightz/
- Talkesport: VCT 2027–2028 partner teams. https://www.talkesport.com/news/valorant/vct-partner-teams-2027-2028/
- Riot Games: No guaranteed paths, inside the new VCT 2027. https://playvalorant.com/en-gb/news/no-guaranteed-paths-inside-the-new-vct-2027/
- Insider Gaming: how VCT 2027's open circuit works. https://insider-gaming.com/riot-games-reveals-how-vct-2027-open-circuit-will-work/
- pley.gg: 2027–2028 partner teams. https://pley.gg/?p=64256
- THESPIKE.GG: v1c after Cloud9's elimination. https://www.thespike.gg/valorant/news/v1c-after-cloud9-s-elimination-maybe-collectively-we-just-don-t-work-great-together/8627

**Game Changers**
- THESPIKE.GG: Cloud9 signs Ghost Gaming's GC roster. https://www.thespike.gg/valorant/news/cloud9-signs-ghost-gaming-game-changers-roster/8355
- THESPIKE.GG: KRÜ Blaze, 2026 Game Changers Championship champions. https://www.thespike.gg/valorant/news/kru-blaze-crowned-valorant-game-changers-championship-2026-champions/9159
- Strafe: KRÜ Blaze defeats Gentle Mates. https://www.strafe.com/news/read/kru-blaze-defeat-gentle-mates-to-win-game-changers-championship-2026/
- Insider Gaming: KRÜ Blaze wins the 2026 championship. https://insider-gaming.com/kru-blaze-wins-valorant-game-changers-championship-2026/

**Game**
- Turbosmurfs: economy guide verified against patch 13.06. https://turbosmurfs.gg/?p=8434
- Dignitas: VALORANT economy guide. https://dignitas.gg/articles/a-detailed-valorant-economy-guide
- Riot Games: patch 1.09 notes (Operator). https://playvalorant.com/en-gb/news/game-updates/valorant-patch-notes-1-09/
- dodge.gg: 2026 Operator guide. https://www.dodge.gg/news/valorant/operator-weapon-guide-2026
- Hotspawn: weapons guide including the Bandit. https://www.hotspawn.com/?p=167957
- Strafe: every VALORANT agent (2026). https://www.strafe.com/articles/read/all-valorant-agents-released-to-date/
- Strafe: agent roles (updated 10/20/2026). https://www.strafe.com/articles/read/valorant-agent-roles-guide/
- Strafe: V26 Act 6 map pool. https://www.strafe.com/articles/read/valorant-active-map-pool/
- Strafe: Fracture and Lotus return in V26 Act 2. https://www.strafe.com/news/read/fracture-and-lotus-rejoin-valorant-map-pool-for-v26-act-2/
- Fragster: Breeze replaces Sunset in V26 Act 1. https://www.fragster.com/valorant-season-26-act-1-map-pool-update-breeze-replaces-sunset/
- THESPIKE.GG: 2026 Stage 1 map stats. https://www.thespike.gg/valorant/news/vct-2026-stage-1-map-stats-how-each-region-approached-the-map-pool-differently/8159
- Beebom: Summit, the new map with reactive walls. https://beebom.com/valorants-new-map-summit-with-reactive-walls-revealed-at-masters-london-2026/
- THESPIKE.GG: Omen dominates Champions 2026. https://www.thespike.gg/valorant/news/the-shadow-king-of-vct-omen-continues-to-dominate-at-valorant-champions-2026/9077
- THESPIKE.GG: most-picked maps at Champions Shanghai 2026. https://www.thespike.gg/valorant/news/most-picked-maps-of-valorant-champions-shanghai-2026-which-battlegrounds-dominated-the-tournament/9072
- THESPIKE.GG: most flexible players at Champions Shanghai. https://www.thespike.gg/valorant/news/most-flexible-players-and-biggest-one-tricks-at-valorant-champions-shanghai/8901

**Coaching staff**
- THESPIKE.GG: interview with analyst slow. https://www.thespike.gg/valorant/news/interview-with-slow-thespike-gg/2328
- Upcomer: the analyst's role in VALORANT. https://upcomer.com/brainiacs-unite-understanding-the-role-of-an-analyst-in-valorant/

**Policy**
- Riot Developer Portal: VALORANT API policy. https://support-developer.riotgames.com/hc/en-us/articles/22698769097107-VALORANT
- Riot Developer Portal: VALORANT documentation. https://developer.riotgames.com/docs/valorant
