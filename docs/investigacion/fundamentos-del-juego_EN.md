*[Español](fundamentos-del-juego.md) · English*

# Game fundamentals: dynamics, objectives, and 5 representative agents

First domain-research pass — the regulatory and mechanical layers of the six niven.md proposes (regulatory, mechanical, empirical, discursive, strategic, epistemological). Without this base, no game-theory concept from `mapeo-conceptos-investigaciones.md` is operationalizable: you can't measure the cost of a signal without knowing what an ability costs, or talk about a "repeated game" without knowing how many rounds a match has.

Sources: `wiki.playvalorant.com` (Agents, Jett, Yoru, Omen, Sova, Cypher, Spike, Credits pages) and one web search for round timer/buy phase/match format, checked against the game's current state rather than the model's training memory, which may be stale relative to patches after January 2026.

---

## Part 1 — Game dynamics and objectives

**Match win condition.** Best of 25 rounds (first to 13). A 12-12 tie goes to overtime: the first team to lead by two rounds wins. From round 25 on, every player gets a fixed 5,000 credits at the start of each overtime round, with 45 seconds to spend it.

**Side swap.** At the match's halfway point (after round 12), teams swap attacker/defender roles.

**Round cycle.**
1. **Buy phase:** 30 seconds in most rounds; 45 seconds in the first round of each half and in overtime.
2. **Action phase:** up to a 100-second round clock. Planting the Spike replaces the round clock with the Spike's 45-second detonation timer.
3. **Resolution:** the round ends by one of the conditions below.

**The Spike.**
- Planting takes 4 seconds.
- Defusing takes 7 continuous seconds; if interrupted after 3.5 seconds, that progress is saved (it doesn't reset to zero, only falls back to the saved checkpoint).
- Detonates 45 seconds after being planted, unless defused first.

**Round-end conditions.**
- The defending team eliminates the entire attacking team before the Spike is planted → defenders win.
- The Spike detonates → attackers win.
- The Spike is defused → defenders win.
- The round clock runs out with no Spike planted → defenders win.
- (Implicit, not confirmed in these sources but it's the game's standard known rule): if the Spike has already been planted and the attacking team is then wiped, the round continues — the detonation countdown keeps running because the objective no longer depends on attackers being alive. **This is flagged as pending direct source confirmation**, not as a verified fact in this pass.

**Economy.**
- Starting credits: 800 in the first round of each half.
- Round win: 3,000 credits.
- Round loss: 1,900 credits; 2,400 on the second consecutive loss; 2,900 on the third or more.
- Exception to the loss bonus: if attackers lose without having planted, or defenders lose after the Spike detonates, that round's survivors get only 1,000 credits (no streak bonus).
- Per kill: 200 credits.
- Spike-plant bonus (attackers only): 300 credits.
- Maximum credits per player: 9,000.
- The community terms **eco round** (buying little or nothing to bank credits) and **force buy** (spending everything despite having few credits, betting on an uneven opponent buy pattern) don't appear as official terminology in the sources consulted, but they're a direct, well-documented consequence of this win/loss structure — they're direct candidates for modeling with the **inspection game** and **mixed strategies** from the game-theory document, not concepts that need to be invented from scratch.

**Available/hidden information.** A complete technical spec of vision/sound/minimap (exact field of view, audio range) wasn't found in these sources. This is left pending a more technical source (possibly GRID's own documentation, which would need to specify how much of this is observable in the data NIVEN will use).

**Competition format.** 11 maps in the general pool at the time of this pass (per the beginner's guide); the active competitive pool rotates and wasn't specifically confirmed in this pass. Bo3/Bo5 formats are standard tournament structure, not a single match's structure — not covered in depth here, left for the strategic/empirical layer.

---

## Part 2 — The 4 functional roles and 5 representative agents

### Roles (source: wiki.playvalorant.com/en-us/Agents)

| Role | Declared function |
|---|---|
| **Duelist** | "self-sufficient fraggers who their team expects, through abilities and skills, to get high frags and seek out engagements first." |
| **Controller** | "experts in slicing up dangerous territory to set their team up for success." |
| **Initiator** | "challenge angles by setting up their team to enter contested ground and push defenders away." |
| **Sentinel** | "defensive experts who can lock down areas and watch flanks, both on attacker and defender rounds." |

### Jett — Duelist

| Ability | Type | Cost | Uses/cooldown | What it does |
|---|---|---|---|---|
| Drift (passive) | Passive | Free | Always active | Hold jump while falling to glide, reducing fall. |
| Cloudburst | Basic | 200 | 2/round | Throws a cloud that forms a brief smoke screen (2.5s) on surface contact; steerable with the crosshair. |
| Updraft | Basic | 150 | 1/round | Instant vertical propulsion (0.6s). |
| Tailwind | Signature | Free | 1/round, resets on 2 kills | Primes a dash; on reactivation, moves fast forward or in the movement direction. |
| Blade Storm | Ultimate | 8 points | — | Five lethal throwing knives; each kill refreshes the set; alt-fire throws the remainder at once. |

**Note for NIVEN:** Tailwind's kill-reset is a direct candidate for **repeated game with reputation** — a player who stacks kills gains extra mobility, a round-by-round measurable change in risk/aggression profile, not just "on a streak" narrative. No obvious connection elsewhere in the kit — Cloudburst/Updraft are standard mobility/utility, not signaling.

### Yoru — Duelist

| Ability | Type | Cost | Uses/cooldown | What it does |
|---|---|---|---|---|
| Fakeout | Basic | 200 | 1/round | A destructible clone (150 HP, lasts 10s) that advances on its own, or is placed as a marker to activate later; if shot, it flashes for 2s. |
| Blindside | Basic | 250 | 1/round | A projectile that, after bouncing, explodes and flashes anyone looking at it (1.5s flash, 0.6s activation delay). |
| Gatecrash | Signature | 150 | 2/round, resets on 2 kills | A beacon (20 HP, lasts 20s) thrown or placed; reactivating teleports Yoru to it; he can also fake the teleport without moving. |
| Dimensional Drift | Ultimate | 8 points | 10s duration | Yoru becomes intangible and invisible; Gatecrash is usable during this state. |

**Note for NIVEN — the strongest of the five for this pass.** Yoru's entire kit is, literally, deception infrastructure the game itself already built — not an interpretation we're adding. Fakeout creates an **observable decoy** that an opponent could mistake for the real player (a direct candidate for a *signaling/pooling equilibrium* — the opponent can't distinguish the real type from the decoy without spending a shot). "Faking the teleport" with Gatecrash is, explicitly, an action designed to be **multivocal** (see *robust action*, Padgett-Ansell, in `mapeo-conceptos-investigaciones.md`): an opponent who sees a beacon activate cannot know whether Yoru actually moved without spending their own verification resources. This makes Yoru the agent with the most direct operationalization of the entire niven.md taxonomy — the connection doesn't need to be forced, it's built into the ability design.

### Omen — Controller

| Ability | Type | Cost | Uses/cooldown | What it does |
|---|---|---|---|---|
| Shrouded Step | Basic | 100 | 2/round | Briefly channels, then teleports to a marked point. |
| Paranoia | Basic | 250 | 1/round | A projectile that applies nearsight and deafens every player in its path for 2s. |
| Dark Cover | Signature | 150 | 2/round, 40s cooldown, 15s duration | Enters "shadow vision" (sees the map without being physically there) and casts a smoke at range, adjustable while placing. |
| From the Shadows | Ultimate | 7 points | 4s teleport | A long-range teleport to any point on the map; during transit, appears as a destructible shade at the destination (the opponent can see it and shoot it before arrival). |

**Note for NIVEN:** Dark Cover (placing smoke without physically exposing himself, viewing the map remotely) is a candidate for one-directional **information denial** — it reduces the opponent's information without Omen risking his actual position, a risk asymmetry that should weigh differently in any "sacrifice" or "exposure" metric. From the Shadows is the interesting inverse case: it's high-value mobility that **is observable and contestable** by the opponent (the shade can be shot), so it's not a free hiding spot — there's a real vulnerability window an inspection-game model (Tsebelis) could capture.

### Sova — Initiator

| Ability | Type | Cost | Uses/cooldown | What it does |
|---|---|---|---|---|
| Owl Drone | Basic | 400 | 1/round, 5s between darts | A controllable drone that fires a dart repeatedly revealing enemies while it tracks them. |
| Shock Bolt | Basic | 150 | 2/round | An explosive arrow dealing area damage (1-75 by distance to center); can be given extra velocity or up to two bounces. |
| Recon Bolt | Signature | Free | 1/round, 50s cooldown | An arrow that repeatedly reveals nearby enemies in range and line of sight; also supports adjustable velocity and up to two bounces. |
| Hunter's Fury | Ultimate | 8 points | 3 shots per activation | Damage waves (80 per shot) that also reveal any enemy hit. |

**Note for NIVEN:** Recon Bolt and Owl Drone are close to the textbook definition of **uncertainty reduction without exposure** (if not destroyed) — the canonical "free information" case that lowers Sova's own uncertainty without necessarily giving the opponent a legible signal about his future intent (beyond "this zone got scanned"). They're also **destructible**, which makes them a measurable *inspection-game* instance: the opponent can pay the cost of destroying them to deny the information — a literal, observable "inspection cost" (how many times is the drone/dart destroyed before it reveals anything?).

### Cypher — Sentinel

| Ability | Type | Cost | Uses/cooldown | What it does |
|---|---|---|---|---|
| Trapwire | Basic | 200 | 2 | A destructible tripwire between two surfaces; if an enemy triggers it and doesn't destroy it in time, they're slowed and their position is revealed after a delay. |
| Cyber Cage | Basic | 100 | 2 | A cylindrical cage blocking vision and emitting an audible cue if an enemy touches it; lasts 7.25s. |
| Spycam | Signature | Free | 1, 20s cooldown (recalled) / 45s (destroyed) | A destructible camera, invisible once placed; can be controlled and fires a dart that reveals positions every 2s until the camera is pulled. |
| Neural Theft | Ultimate | 7 points | — | Activated on a dead enemy; after a delay, "steals" two instant reveals of living enemies' positions. |

**Note for NIVEN:** Cypher's entire kit is passive, persistent surveillance (a direct contrast to Sova's active scanning) — the clearest **counterintelligence** case on the "detect the one coming to scout you" side: Trapwire and Spycam pose the same question as the inspection game (does the opponent pay the cost of destroying the trap/camera, or advance blind?). Neural Theft is a different, more unusual case: it converts a kill that already happened into additional information about the living — a retroactive recontextualization of a past death's value, close to the original brainstorm's "strategic sacrifice" idea, though here it isn't the victim who chooses the sacrifice.

---

## Discrepancies and open uncertainties found

- No direct source confirmed what happens to the Spike's detonation timer if the entire attacking team is eliminated after planting (assumed, from general game knowledge, that the Spike keeps running — but this is flagged as unverified in this pass, not as fact).
- The exact active competitive map pool and vision/sound specifics (field of view, audio range) didn't appear in the sources consulted; they may live in more technical documentation or in GRID's own documentation.
- The terms "eco round" and "force buy" aren't official terminology in the sources reviewed — they're community/analyst terminology, consistent with the credit system but not confirmed word-for-word in an official source.

## What's left for the next pass

- The rest of the roster (not covered here) — particularly agents with team-wide or collective-reveal mechanics not represented in these 5.
- The empirical (real professional matches), discursive (coach/analyst debate), and strategic (current competitive doctrine) layers — this pass covered only the regulatory and mechanical ones.
- The epistemological layer (what each player knows at each moment) requires cross-referencing this with GRID's actual data granularity, not yet inspected.
- Directly confirming in an official source what happens to the Spike after a full post-plant wipe of the attacking team.

## Attribution

Rules and ability data taken from `wiki.playvalorant.com` (Agents, Jett, Yoru, Omen, Sova, Cypher, Spike, Credits pages) and from one targeted web search for round timer/buy phase/match format (tech-critter.com, neuralboost.gg, among other aggregated results — see the verification note above). No data in this document comes from the model's unverified training memory.
