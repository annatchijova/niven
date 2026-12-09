# NIVEN

> Status: level 1 in progress, scoped to VALORANT, map Lotus, teams Cloud9 / Cloud9 GC / Leviatan. A canonical data pipeline, three hypothesis engines (site concession, zone-repetition clustering, and a counterintelligence detection-horizon built on both), and a narrator with a post-hoc fidelity check exist and are tested (`src/niven/`, `tests/`) — see [Project status](#project-status) for exactly what that does and does not cover, including a real multiple-comparisons correction this session's own early results needed. There is still no demo and no UI.

## The problem

A VALORANT coaching staff watches a rival team concede the same site early, round after round, and has to decide what that means before the next match: a weakness to exploit, a resource-preservation choice, a deliberate pattern meant to condition the opponent's response, or just noise with five rounds of sample size. Most scouting tools answer "what happened" — kill counts, heatmaps, win rates by agent. None of them are built to tell these explanations apart, or to say when the evidence genuinely can't.

The same gap exists in reverse: a team rarely asks what an opponent studying their own public match history could infer — and exploit — about them.

## What NIVEN is

A competitive-intelligence research platform for VALORANT coaching staff and analysts, built around a question analytics dashboards don't ask: **given an observed pattern, which of several competing explanations does the evidence actually support — and which remain indistinguishable?**

NIVEN treats a match as a sequence of decisions made under incomplete information by two coalitions of five agents, each trying to infer, anticipate, and sometimes manipulate the other's model of them. That framing pulls in game theory (signaling, repeated games, level-k reasoning), network analysis (relational roles, hidden contribution, structural equivalence), and abductive reasoning (rival hypotheses, discriminating evidence, explicit abstention when evidence underdetermines the answer) — applied to a domain where human decisions already leave structured, replayable data.

It is not a VALORANT-playing AI, and it does not require anyone on the team to know how to play VALORANT. The intended user is the coaching staff, not the player on the server.

## Approach

Two engines sit at the core:

- **Intelligence** — what can we infer about an opponent's patterns, and what rival explanations are consistent with the same evidence?
- **Counterintelligence** — what could an opponent infer about us from the same kind of public data we use on them?

Downstream of both: strategic design and simulation modules that turn a confirmed pattern into alternatives worth considering, and a decision-support layer that presents a hypothesis, the evidence for and against it, and a confidence level — never a bare verdict with the reasoning hidden.

A language model, if one is used anywhere in the pipeline, narrates an already-computed result. It does not produce the verdict.

## Project status

Research first, then level 1, built on what the research found rather than on assumption — see [`docs/investigacion/`](docs/investigacion/README.md) for the domain and literature work (game theory, network theory, abductive inference, VALORANT mechanics and competitive practice) that scoped it.

**What exists and is tested, as of this session:**

- A canonical round extractor (`src/niven/data/`) that reads GRID's VALORANT event feeds directly and turns them into per-round records (side, economy, outcome, spike-plant position). Verified against the official box score for every series involving Cloud9, Cloud9 GC, and Leviatan — not spot-checked.
- Three hypothesis engines (`src/niven/engine/`), sharing one sealing step: **site concession** (does a defending team give up one Lotus zone early, repeatedly, and which rival explanation — weakness, resource-saving, conditioning, noise — survives the evidence), **zone repetition** (per map: does the *same* zone recur in a suspicious streak, which the marginal rate test structurally can't see), and **detection horizon** (counterintelligence: re-running the other two over a growing chronological prefix of a team's own matches, to ask how many of our own public maps a rival studying us would have needed before a pattern became visible). Every verdict is sealed (SHA-256 over a type-tagged canonical encoding, no float anywhere in the decision path) and re-verified deterministic across separate processes.
- A narrator (`src/niven/narrator/`) that takes an already-sealed verdict and produces prose in it without being able to change a figure — a deterministic no-API backend, a real Claude-backed one, and a real OpenAI-compatible one (run live against a local Ollama model). A post-hoc fidelity check (`niven.narrator.fidelity`) catches a narration that gets a sealed figure wrong anyway: caught live, twice, against a local model that quoted the wrong zone and streak length once, and invented a second nonexistent finding once.
- 39 automated tests (`tests/`).

**Run so far, honestly reported — including a correction to an earlier claim.** A first pass reported a real-looking finding (Leviatan conceding a Lotus zone six times in a row against VISA KRU Blaze, p≈0.023) as significant. It wasn't, once corrected for the actual number of independent tests this project was running: testing 16 games (or 13 chronological prefixes, for the detection-horizon question) at a nominal alpha=0.05 each means the chance that *something* clears 0.05 by pure chance is far higher than 5%. Every hypothesis engine now applies a Bonferroni correction — divides alpha by however many tests it actually ran — before calling anything significant, and reports the corrected threshold alongside the raw p-value for anyone to re-check. Under that correction: zone-repetition clustering is ABSTAIN for every team, at every map, today. The one finding that survives correction is on site concession: Cloud9 holds Lotus's "mid" zone significantly longer than the map average (p=0.0018, corrected threshold 0.0167 across 3 zones) — and detection-horizon shows that pattern would only have become visible to an outside observer after 12 of Cloud9's own 13 Lotus maps, not sooner. Cloud9 GC (55 rounds) and Leviatan's concession question remain ABSTAIN at this sample size.

**Not yet built:** every other map, League of Legends, any demo or UI.

## License

Apache License 2.0 — see [LICENSE](LICENSE).
