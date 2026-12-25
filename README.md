# NIVEN

> Status: level 1 complete; level 2 (domain breadth) in progress. NIVEN is scoped to VALORANT, maps Lotus, Haven, Split, and Ascent, and teams Cloud9 / Cloud9 GC / Leviatan. The codebase includes a canonical data pipeline, four hypothesis engines, a counterintelligence layer built on three of them, and a narrator with a post-hoc fidelity check (`src/niven/`, `tests/`). A static demo is published; there is no interactive UI. See [Project status](#project-status) for scope and evidence, including the multiple-comparisons correction prompted by an earlier result.

## The problem

A VALORANT coaching staff watches a rival team concede the same site early, round after round, and has to decide what that means before the next match: a weakness to exploit, a resource-preservation choice, a deliberate pattern meant to condition the opponent's response, or just noise with five rounds of sample size. Most scouting tools answer "what happened" — kill counts, heatmaps, win rates by agent. None of them are built to tell these explanations apart, or to say when the evidence genuinely can't.

The same gap exists in reverse: a team rarely asks what an opponent studying their own public match history could infer — and exploit — about them.

## What NIVEN is

A competitive-intelligence research platform for VALORANT coaching staff and analysts, built around a question analytics dashboards don't ask: **given an observed pattern, which of several competing explanations does the evidence actually support — and which remain indistinguishable?**

NIVEN treats a match as a sequence of decisions made under incomplete information by two coalitions of five agents, each trying to infer, anticipate, and sometimes manipulate the other's model of them. That framing pulls in game theory (signaling, repeated games, level-k reasoning), network analysis (relational roles, hidden contribution, structural equivalence), and abductive reasoning (rival hypotheses, discriminating evidence, explicit abstention when evidence underdetermines the answer) — applied to a domain where human decisions already leave structured, replayable data.

It is not a VALORANT-playing AI, and it does not require anyone on the team to know how to play VALORANT. The intended user is the coaching staff, not the player on the server.

## Demo

[Open the published static demo](https://annatchijova.github.io/niven/). It presents five curated findings from real engine runs; the page has no backend and does not recompute them. Its figures are manually frozen snapshots, not a live analysis, and it does not redistribute raw GRID data.

## Approach

Two engines sit at the core:

- **Intelligence** — what can we infer about an opponent's patterns, and what rival explanations are consistent with the same evidence?
- **Counterintelligence** — what could an opponent infer about us from the same kind of public data we use on them?

Downstream of both: strategic design and simulation modules that turn a confirmed pattern into alternatives worth considering, and a decision-support layer that presents a hypothesis, the evidence for and against it, and a confidence level — never a bare verdict with the reasoning hidden.

A language model, if one is used anywhere in the pipeline, narrates an already-computed result. It does not produce the verdict.

## Project status

Research first, then level 1, built on what the research found rather than on assumption — see [`docs/investigacion/`](docs/investigacion/README.md) for the domain and literature work (game theory, network theory, abductive inference, VALORANT mechanics and competitive practice) that scoped it.

**What exists and is tested:**

- A canonical round extractor (`src/niven/data/`) that reads GRID's VALORANT event feeds directly and turns them into per-round records (side, economy, outcome, spike-plant position, Operator holder and position). Verified against the official box score for every series involving Cloud9, Cloud9 GC, and Leviatan — not spot-checked.
- A second extractor (`niven/data/ability_casts.py`) joining the VALORANT ability-cast supplement — a separate dataset — to those same rounds by timestamp. It reads each round's own map off the existing `games` table and classifies accordingly; a map with no derived zone boundaries yet is skipped per-round, never guessed into the wrong one.
- Four hypothesis engines (`src/niven/engine/`), sharing one sealing step and, where sample size allows, one Bonferroni-corrected exact-test machinery:
  - **site concession** — does a defending team give up one zone early, repeatedly, and which rival explanation (weakness, resource-saving, conditioning, noise) survives the evidence; also surfaces the opposite, equally real finding (a zone held *longer* than average) instead of discarding it as noise.
  - **zone repetition** — per game: does the *same* zone recur in a suspicious streak, which the marginal-rate test above structurally can't see.
  - **Operator profile** (hackathon blueprint b) — economic-discipline flagging (off-economy buys, enumerated as plain facts) plus a descriptive, explicitly non-statistical zone count, honest about a sample too thin (0-59 Operator rounds per team-map) for any exact test.
  - **utility zone bias** (hackathon blueprint a) — does a team cast ability utility disproportionately in one zone, per side, against the field of every other team in this dataset. Caster position only, never landing position: confirmed, before writing any model, that landing location isn't recoverable here (the ability supplement never carries it, and GRID's `structures` field, which could have, is empty throughout for VALORANT).
  - **detection horizon** — counterintelligence, built on the three engines above that have a real hypothesis test: re-running each over a growing chronological prefix of a team's own matches, to ask how many of our own public maps a rival studying us would have needed before a pattern became visible. Operator has no entry here — nothing for it to threshold.

  Every verdict is sealed (SHA-256 over a type-tagged canonical encoding, no float anywhere in the decision path) and re-verified deterministic across separate processes.
- Zone boundaries and the "early plant" threshold are derived per map from real plant positions, never assumed to transfer: Lotus's three sites separate on `y`, Haven's three on `x`, and Split and Ascent each have two clusters on `x`. Ascent's split is a single 7502-unit gap, 27x the next-largest, present in all 8 of its patches and all 8 of its team pairings. Its median plant time (61.5 s over 141 plants) is the slowest of the four maps, so copying another map's "early" threshold would have mislabeled roughly a third of its plants. The patch check compares only outer coordinate ranges; it does not establish that every internal zone boundary is unchanged.
- A narrator (`src/niven/narrator/`) that takes an already-sealed verdict and produces prose in it without being able to change a figure — a deterministic no-API backend, a real Claude-backed one, and a real OpenAI-compatible one (run live against a local Ollama model). A post-hoc fidelity check (`niven.narrator.fidelity`) catches a narration that gets a sealed figure wrong anyway: caught live, twice, against a local model that quoted the wrong zone and streak length once, and invented a second nonexistent finding once.
- 85 automated tests (`tests/`).

**Run so far, honestly reported — including a correction to an earlier claim.** A first pass reported a real-looking finding (Leviatan conceding a Lotus zone six times in a row against VISA KRU Blaze, p≈0.023) as significant. It wasn't, once corrected for the actual number of independent tests this project was running: testing 16 games at a nominal alpha=0.05 each means the chance that *something* clears 0.05 by pure chance is far higher than 5%. Every hypothesis engine now applies a Bonferroni correction — divides alpha by however many tests it actually ran, including an additional outer correction in `detection_horizon` for the number of chronological prefixes it looks at — and reports the corrected threshold alongside the raw p-value for anyone to re-check. Under that correction: zone-repetition clustering is ABSTAIN for every team, at every map, today. Site concession's one surviving finding: Cloud9 holds Lotus's "mid" zone significantly longer than the map average (p=0.0018, corrected threshold 0.0167 across 3 zones) — detection-horizon shows that pattern would only have become visible to an outside observer after 12 of Cloud9's own 13 Lotus maps, not sooner. Utility zone bias, by contrast, has enough real volume (21,881 Lotus casts; comparable on Haven) to turn up several modest-but-significant effects per team, typically detectable within 1-10 of a team's own maps — reported with effect size alongside p-value, since a large sample can make a small, maybe tactically irrelevant shift "significant." Operator buy discipline is clean for all three teams across Lotus, Haven, and Split: no off-economy buy recorded yet.

**Cross-map Operator comparison, and what the holdout map actually showed.** The earlier claim: Cloud9 GC bought an Operator in 43 of 272 rounds across Lotus, Haven, and Split, versus 133 of 1,433 for Cloud9 and Leviatan combined (`p≈0.0022`, two-sided Fisher test, unadjusted). That pattern was noticed in per-map descriptive views and then tested on pooled data — "noticed a pattern, confirmed it" — so it was flagged as exploratory, pending a holdout map. Ascent is that holdout, and it returned two separate results, neither of which is a confirmation:

- **The holdout itself is underpowered, so it neither confirms nor refutes.** On Ascent alone, Cloud9 GC bought an Operator in 4 of 21 rounds (19.0%) against 40 of 224 (17.9%) for the other two, `p=1.0`, ABSTAIN. But 21 rounds is too few to decide anything: against that field, no focus count below 8 of 21 (38.1%) reaches `p<0.05`, and the originally claimed rate (15.8%) predicts about 3 of 21. The holdout could not have fired even if the original effect were exactly real, so ABSTAIN here means "no power", not "disconfirmed."
- **The per-map breakdown does undercut the pooled reading, independently of the holdout.** Adding a fourth map made the pooled rate's non-homogeneity visible: Lotus 12.9% vs 2.4%, Split 29.5% vs 13.6%, Ascent 19.0% vs 17.9% — but Haven 13.6% vs **15.7%**, the other way around. Cloud9 GC also plays half its tracked rounds on Lotus, the one map where the field almost never buys an Operator (2.4%), so round mix inflates the pooled gap. The pooled number is still what it is (now 47/293 vs 173/1,657, `p≈0.0068` across four maps), but it describes an aggregate that no single map reproduces on its own, not a general Operator preference. `evaluate_pooled_buy_rate` now carries the per-map counts and a `direction_holds_on_every_map` flag inside the sealed verdict, so the aggregate can no longer be read as a per-map trait; for Cloud9 GC that flag is `false`.

**Ascent, the fourth map, run end to end.** Site concession: ABSTAIN for all three teams (5-57 defense rounds with a plant each). Zone repetition: ABSTAIN for all three. Operator buy discipline: clean — no off-economy buy on Ascent either. Utility zone bias: real effects on both sides for Cloud9 (attacker `p≈0.011`, defender `p≈0.0022`, corrected threshold 0.025 across 2 zones) and on the defender side for Cloud9 GC (`p≈0.014`) and Leviatan (`p≈0.011`); attacker side ABSTAIN for both of those. Detection horizon runs on Ascent, but with 1-8 of a team's own maps available there, a `None` horizon mostly reflects how little Ascent history exists, not that no pattern exists.

**Not yet built:** any map beyond Lotus, Haven, Split, and Ascent, League of Legends, or an interactive UI.

## License

Apache License 2.0 — see [LICENSE](LICENSE).
