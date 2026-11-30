# NIVEN

> Status: concept phase. This README describes intent, not shipped behavior — there is no engine, no data pipeline, and no UI yet. It will be rewritten as the system takes shape.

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

Pre-implementation. Current phase is domain and literature research (game theory, network theory, abductive inference, VALORANT mechanics and competitive practice) to determine which of these phenomena are actually observable in available match data before any architecture is fixed by assumption rather than evidence.

Research notes: [`docs/investigacion/`](docs/investigacion/README.md).

## License

Apache License 2.0 — see [LICENSE](LICENSE).
