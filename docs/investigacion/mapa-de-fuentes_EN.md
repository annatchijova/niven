*[Español](mapa-de-fuentes.md) · English*

# Source map: the empirical, discursive, and strategic layers

**This is not an analysis. It is a source map.** It says what exists, where, how to access it, and how reliable each thing looks, so Anna can decide where to start her own reading. None of the sources listed here were read in depth — that's deliberately manual work, not delegated, consistent with how the rest of this research has been handled.

This covers the three layers still missing of the six niven.md proposes: empirical, discursive, and strategic. The first two (regulatory, mechanical) are already in `fundamentos-del-juego.md`. The sixth (epistemological) isn't a sourcing problem but a design question for NIVEN's own engine — out of scope here.

---

## 1. Empirical layer — professional matches with reconstructible data

| Source | What it exposes | Format | Access | Coverage/currency |
|---|---|---|---|---|
| **GRID — File Download API** (`docs.grid.gg`, hackathon-specific section at `grid.helpjuice.com/cloud9-x-jetbrains-hackathon`) | **Confirmed (updated after reviewing the starter package directly):** VALORANT IS enabled — 857 series and 2,078 maps, covering VCT Americas 2025 (Kickoff, Stage 1, Stage 2), Masters Toronto 2025, and Game Changers 2025-2026. One `.jsonl.zst` file per series with ability-use events, damage/kills, round/freezetime start and end, Spike plant/defuse/detonation, item pickup/drop, ultimate-orb pickup; team/player/map-level state; positions as `{x,y}` in centimeters | Compressed JSONL (`.zst`, not `.zip` as previously noted before verification) | Requires `x-api-key` | GRID is Riot's official data partner; confirmed 2025-2026 pro match coverage — **real caveats:** no purchase-event schema (inferred from inventory/money deltas), lower position sampling in VCT Americas 2025 (1/sec instead of 5/sec), reversible events with a `!` prefix, known gaps (series `2855902` invalidated), full repo ~1.4GB but uncompressed VALORANT data ~160GB (requires streaming), no audio/vision/comms (what each player knew has to be reconstructed) |
| **Riot Games Open Access** (`grid.gg/riot-open-access`) | Central Data Feed + Series State API (including Loopfeed) for VCT, free for students/researchers/hobbyists/early-stage developers. Officially launched **November 17, 2026** | API (live data with a 5-minute delay) | Free, requires registration | New — announced less than two weeks before this research; historical backward coverage not yet confirmed, see `grid.helpjuice.com/.../what-historical-data-does-grid-offer` |
| **vlr.gg** | Results, per-match/map stats (K/D/A, ACS, rating), round-by-round data, kill matrix, economy breakdown, head-to-head history, map veto | HTML (public site); third-party unofficial APIs scrape it (see below) | Free, no official API of its own | Broad, actively maintained coverage of the pro scene — the de facto community reference |
| **Unofficial APIs over vlr.gg** (`vlrggapi`, `vlr-gg-api`, Apify scraper, `VLRdevAPI`, Kaggle dataset) | Same vlr.gg data, as typed JSON, without hand-scraping HTML | JSON / Python SDK | Free, some with no API key | Depend on the maintainer keeping the scraper updated — real risk one is abandoned; check recent repo activity before relying on a specific one |

**Payment/subscription risk:** none of the above appear to require payment at the access level NIVEN would need (GRID via the hackathon program + Open Access; vlr.gg is free). The real risk is no longer whether GRID exposes VALORANT (confirmed it does) but the data-quality caveats listed above — in particular the lack of purchase events and of vision/audio, which directly bound how much of "what each player knew at each moment" can be reconstructed (see `fundamentos-del-juego.md`, information section).

**Policy note (Riot, not GRID):** VALORANT's public developer API policy lists pre-match scouting as a non-approved use case. That restriction covers the public API (ranked data), not the professional esports data GRID distributes as the VCT's official data provider — Category 1 of the hackathon explicitly asks for a scouting tool built on that data. No conflict appears to exist, but this is a reading, not a legal confirmation — see `dominio-hackathon-y-perfilamiento_EN.md` §6 for the detail and its explicit non-legal-advice caveat.

**Where to start:** test the File Download API against a real `series_id` (no longer need to confirm it's enabled — that's settled), and in parallel, generate a Riot Games Open Access API key to compare what each channel gives for the same match.

---

## 2. Discursive layer — analyst, coach, and player commentary

| Source | What it is | Why it's relevant | Risk |
|---|---|---|---|
| **The VALORANT Coach (Noizeeh)** — YouTube | Pro-player VOD reviews, VCT coverage, improvement guides, run by a coach with 10+ years in esports | Explicit commentary on why a tactical decision was good or bad, not just what happened | One person's opinion — useful as an entry point, not as consensus |
| **Valorant Ascended** — YouTube | High-level analysis of pro plays and strategy by a content creator for Acend Club | Perspective from inside a pro org | Same individual-opinion risk |
| **Plat Chat VALORANT** — podcast (listed at `vlr.gg/18690`) | Panel with a VCT caster/analyst, a former CS team owner, a VCT caster, and a former Overwatch pro/caster | Multi-voice discussion format, not a single opinion — better for spotting where analysts **disagree**, which is exactly where genuine research questions appear (flagged as valuable in niven.md) | Conversational format, not a citable document — needs your own notes, no confirmed structured transcript |
| **VCT analyst accounts on X**: Fritzz (@fritzzcasts, VCT/Nodwin), Lothar (VCT EMEA analyst), Bramz (@bramzFPS, French VCT caster/analyst), Adeux (@adeuxVAL, LVP/VCT EMEA analyst), MitchMan (VCT EMEA commentator) | Threads and clips of tactical analysis on specific plays | Fast access to professional reading of a concrete play, close to match time | Several search hits found are old posts (2021-2023) — **recent activity on each account needs to be checked before treating it as a current source**, don't assume from the search result alone |
| **Forums/community** (vlr.gg has its own integrated forum, plus subreddits) | Fan discussion, sometimes from pro-scene people under pseudonyms | High volume, can have real signal mixed with noise | No rigor filter — treat as a source of hypotheses to verify, never as evidence on its own |

**Payment/subscription risk:** none of these channels require payment to consume the relevant content.

**Where to start:** Plat Chat VALORANT, specifically for its panel format — it's the source most likely to show real disagreement between analysts about the same play, which niven.md already identified as the most productive entry point into this layer.

---

## 3. Strategic layer — tactical doctrine, compositions, patch trends

**Important warning found in this pass:** most of the agent "tier lists" that show up in a generic search (u.gg, lfcarry, valohub, metabot.gg, propelrc, battlepooja) are built on **ranked-queue data**, not the professional VCT scene. They're legitimate sources for understanding the patch's general metagame, but **they are not equivalent to professional competitive doctrine** — mixing them without that distinction would be exactly the kind of methodological error niven.md wants to avoid (confusing "what most people play in ranked" with "what pro teams play, and why").

| Source | What it is | Level | Risk |
|---|---|---|---|
| **vlr.gg** (its own forums + articles, e.g. "VCT Champions 2026 tier list," "Vct comps that were good before") | Composition and metagame analysis specifically about the **professional** scene, written by the competitive community | Pro (VCT) | Variable quality depending on the thread/article's author — it's community content, not editorial |
| **Ranked tier lists** (u.gg, lfcarry, valohub, metabot.gg, redbull, esports.gg) | Win rate and pick rate per agent, grouped by ranked-queue tier | Ranked, not pro | Useful only as contrast — "this is what the player base plays" vs. "this is what pro teams play," never as a substitute for one or the other |
| **Post-tournament VCT recaps** (esports media coverage, e.g. Inven Global, Wikipedia articles on each 2026 VCT event) | Results and post-event analysis for major events (Masters, Champions) | Pro | Good source for result context; deep tactical analysis usually lives in video (VOD review), not in the recap text |

**Payment/subscription risk:** none of the above requires payment.

**Where to start:** vlr.gg directly — not a third-party tier list — specifically looking for threads/articles tagged as VCT comp analysis (not ranked), and cross-referencing winning compositions from recent 2026 Masters/Champions against what discursive-layer analysts say about those same matches.

---

## Summary by layer

| Layer | Concrete sources found | Source-poor? |
|---|---|---|
| Empirical | 4 (GRID hackathon endpoint, Riot Open Access, vlr.gg, unofficial APIs over vlr.gg) | No — this is the layer with the most structure and programmatic-access variety |
| Discursive | 3 source types + 5 individual X accounts | No, but it's the most scattered, and the one that most needs manual verification of currency |
| Strategic | 3 source types, with an important distinction (ranked vs. pro) that must stay explicit | No, but the specific risk is unknowingly mixing levels |

No layer turned out to be source-poor — the domain is far more publicly documented than one would assume before actually searching. The risk isn't lack of material: it's unintentionally mixing levels (ranked vs. pro) and the need to verify accounts/channels are actually current before citing them as active sources.

## What's still pending

- Test GRID's File Download API against a real `series_id` to validate in practice the fields already documented (confirmed what it exposes — still needs confirming at runtime).
- Verify recent activity (last few months, not stale search hits) on the listed X accounts before following them as working sources.
- Once Anna does her own manual reading of these sources, this document should be updated with what actually turned out to be useful and what didn't — it's a starting point, not a closed catalog.
