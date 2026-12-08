# NIVEN

> Status: level 1 in progress, scoped to VALORANT, map Lotus, teams Cloud9 / Cloud9 GC / Leviatan. A canonical data pipeline, one hypothesis engine (site concession, with explicit ABSTAIN), and a narrator exist and are tested (`src/niven/`, `tests/`) — see [Project status](#project-status) for exactly what that does and does not cover. There is still no demo, no UI, and only one of the questions this README describes is implemented.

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
- One hypothesis engine (`src/niven/engine/`) for the README's own example: does a defending team give up one Lotus zone early, repeatedly, and which rival explanation (weakness, resource-saving, conditioning, noise) survives the evidence. Every verdict is sealed (SHA-256 over a type-tagged canonical encoding, no float anywhere in the decision path) and re-verified deterministic across separate processes.
- A narrator (`src/niven/narrator/`) that takes an already-sealed verdict and produces prose in it without being able to change a figure — a deterministic, no-API backend for tests and demos, and a real Claude-backed one, structurally ready but not yet exercised live.
- 18 automated tests (`tests/`).

**Run so far, honestly reported:** both directions this README promises actually ran against real Lotus data. Intelligence, on Leviatan (18 maps, chosen for volume over any team Cloud9 has actually played): every zone comes back ABSTAIN on the concession question at this sample size. Counterintelligence, on Cloud9 (20 maps): same ABSTAIN on concession, but a real, independent finding fell out of checking the test's own assumptions before narrating a null result — Cloud9 holds Lotus's "mid" zone significantly longer than the map average (p=0.0018), the opposite of concession, which the engine now reports as its own finding instead of silently discarding it as noise. Cloud9 GC (55 rounds, the newest slice of the dataset) is too small a sample for any of this yet — ABSTAIN across the board, honestly.

**Not yet built:** every other map, League of Legends, the exposure-index / counterintelligence questions beyond this one hypothesis, any demo or UI, and a live run of the Claude-backed narrator.

## License

Apache License 2.0 — see [LICENSE](LICENSE).
