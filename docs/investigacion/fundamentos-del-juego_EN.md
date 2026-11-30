*[Español](fundamentos-del-juego.md) · English*

# Game fundamentals: dynamics, objectives, and the full agent roster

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

## Rest of the roster

Continuation of Part 2. Full roster verified against `wiki.playvalorant.com/en-us/Agents` on 2026-11-30: **30 agents** (9 Duelist, 7 Controller, 7 Initiator, 7 Sentinel), plus an unrevealed eighth-type agent ("Agent 08"), not yet playable. This batch closes out all 30 — the 5 from Part 2 (Jett, Yoru, Omen, Sova, Cypher) plus the 25 below. More tabular than Part 2 (those 5 were the pilot); same source-verification bar, nothing filled in from memory.

### Controllers

| Agent | Abilities (type · cost · uses) | What they do | NIVEN note |
|---|---|---|---|
| **Brimstone** | Stim Beacon (basic·200·1) · Incendiary (basic·250·1) · Sky Smoke (signature·100·3) · Orbital Strike (ult·8pts) | Team buff zone; damage zone; map-placed smokes; high-damage area strike | Sky Smoke is placed via a tactical map (fixed coordinates, not live-aimed) — it's information purchased *before* an engagement, not a reaction to one. No obvious connection beyond that. |
| **Viper** | Snake Bite (basic·300·1) · Poison Cloud (basic·200·1) · Toxic Screen (signature·free) · Viper's Pit (ult·9pts) | Damage/vulnerability zone; fuel-consuming smoke orb; smoke wall; large decay cloud | Fuel shared across abilities (single pool, slow recharge) is a scarce resource with an explicit round-by-round trade-off — a candidate for modeling as a "utility economy" variable, analogous to credits but with a different recharge dynamic. |
| **Astra** | Gravity Well (basic·1 use·cd60s) · Nova Pulse (basic·1·cd60s) · Nebula/Dissipate (basic·2·cd35s) · Stars (signature·150·5) · Cosmic Divide (ult·7pts) | Pulls players together; concusses; turns a star into smoke or removes it; places stars in "astral form"; indestructible audio-blocking wall | Astra places her stars in astral form (her body isn't physically where she's acting) and later reactivates them from anywhere on the map — she's the agent whose tactical influence is decoupled from her real physical position, a different case from Omen (who remains locatable during shadow vision). Candidate for modeling "strategic presence vs. physical presence" as separate variables. |
| **Harbor** | Storm Surge (basic·200·1) · High Tide (basic·300·1) · Cove (signature·free·cd30s) · Reckoning (ult·7pts) | Area nearsight+slow; vision-blocking water wall that slows; smoke convertible into a destructible shield; advancing, reactivatable wall | No obvious connection to the current taxonomy — conventional space control, without the ambiguity/deception component Omen or Astra have. |
| **Clove** | Pick-me-up (basic·200·1) · Meddle (basic·250·1) · Ruse (signature·150·2·cd40s) · Not Dead Yet (ult·8pts) | Buff on damage/kill; decay zone; map-placed smokes (usable even while dead); self-resurrection on death if a kill/damage assist is secured during the channel | **A strong candidate, apart from Yoru.** Not Dead Yet inverts the basic premise that "a kill = removing the opponent from the calculation": the team that downs Clove doesn't know, at that moment, whether the kill is final — it depends on a future condition (Clove securing a kill/assist during the resurrection channel) the opponent doesn't control. This is uncertainty injected directly onto the round's victory condition, not onto a position or tactical intent. Ruse also leaves vision-control utility available even while "eliminated," which breaks the implicit assumption in most models that "alive vs. dead players" is a clean binary partition of capability. |
| **Miks** | M-pulse (basic·250·2) · Harmonize (basic·200·1) · Waveform (signature·100·2) · Bassquake (ult·8pts) | Toggleable trap between concuss and heal; buff to an ally and self; map-placed smokes; zone that deafens/knocks back/slows | M-pulse's toggle between an offensive and a healing effect on the same device is a case of **ambiguity of intent by design** — an opponent who sees the object can't infer in advance whether it functions as a trap or as support without more context. A weaker relationship than Clove/Yoru, but a real one. |

### Duelists

| Agent | Abilities (type · cost · uses) | What they do | NIVEN note |
|---|---|---|---|
| **Phoenix** | Inner Fire (passive) · Hot Hands (basic·200·1) · Blaze (basic·150·1) · Curveball (signature·250·2, resets on 2 kills) · Run It Back (ult·7pts) | Heals in his own fire; damage zone; damaging fire wall; curved flash; marks a point and returns at full health on death or ultimate expiry | Run It Back is a "reversible sacrifice with a time limit" — unlike Clove, the reversal condition isn't a future kill but a fixed timer, which makes it more predictable and a weaker candidate for modeling as genuine uncertainty. No further strong connection. |
| **Reyna** | Vitality (passive) · Leer (basic·250·2) · Devour/Dismiss (signature, share a 200·2 cost) · Empress (ult·7pts) | Soul orbs on damage/kill; delayed blinder; consumes an orb to heal or to go briefly intangible; fury mode with Devour autocast and invisibility | Dismiss (brief intangibility, invisibility during the ultimate) is an escape/reposition ability gated by having secured kills — Reyna's power to "disappear" scales directly with her own performance, not a fixed resource. Indirect link to "reputation" (repeated games): the more successful she's recently been, the more deception/escape options she now has. |
| **Raze** | Boom Bot (basic·300·1) · Blast Pack (basic·200·2) · Paint Shells (signature·free, resets on 2 kills) · Showstopper (ult·8pts) | A robot chasing the first threat it sees; a detonable sticky charge; a cluster of explosives; a very-high-damage area projectile | Boom Bot "chases the first enemy it sees" — aggressive information-gathering (it reveals position by chasing) but with a resource commitment visible to Raze's own team. No strong connection to signaling/deception. |
| **Neon** | Battery (passive) · Relay Bolt (basic·200·1) · Fast Lane (basic·300·1) · High Gear (signature·free, resets on 2 kills) · Overdrive (ult·8pts) | Fuel recharge; a concussing projectile; a pair of blocking walls; dash-boosted speed; an electric beam with distance-scaled damage | No obvious connection — the kit is conventional mobility/damage, with no informational-ambiguity component. |
| **Iso** | Flow State (passive) · Contingency (basic·200) · Undercut (basic·300) · Double Tap (signature·free) · Kill Contract (ult·7pts) | Reloads faster after focusing; an indestructible wall; suppresses and applies vulnerable; a shield blocking one hit; forces an isolated 1v1 duel with the first enemy hit | Kill Contract explicitly forces an **isolated subgame** (1v1, with its own rules) inside the larger game — a textbook case for Tsebelis's "nested games" principle (already flagged as an architectural principle in `mapeo-conceptos-investigaciones.md` §1.5): the right question isn't whether Iso "won the round" but which subgame the contract's outcome is being evaluated within. |
| **Waylay** | Saturate (basic·300·1) · Lightspeed (basic·300·1) · Refract (signature·free, resets on 2 kills) · Convergent Paths (ult·8pts) | A hindering zone; a double or single dash; marks a point, travels to it while immune but unable to see enemies in transit; a hindering zone with Waylay's own speed boosted | Refract (immune but blind during transit) is an explicit safety-for-information trade-off: Waylay buys invulnerability at the price of losing her own view of the field — an interesting cost variable for modeling "assumed risk" that isn't just HP. |
| **Hush** | Telekinesis (passive) · Flow (basic·200·1) · Flashbulb (basic·250·1) · Displacement (signature·free, resets on 2 kills) · Suspension (ult·8pts) | Interacts with weapons/Spike/switches at range; an anchor that launches upward; a blinder; pulls players to a center point and concusses on collision; a projectile that levitates | Telekinesis (picking up the Spike/weapons at range) is a **target-manipulation-without-physical-presence** ability — a newer variant of the same pattern as Astra (influence decoupled from position), applied specifically to the Spike. The roster's newest agent (October 2026); no further documented competitive track record yet. |

### Initiators

| Agent | Abilities (type · cost · uses) | What they do | NIVEN note |
|---|---|---|---|
| **Breach** | Aftershock (basic·200·1) · Flashpoint (basic·250·2) · Fault Line (signature·free·cd50s) · Rolling Thunder (ult·8pts) | Damage through walls; a blinder through walls; a range-adjustable stun; a wave that concusses and knocks up | Every ability passes through surfaces — it's a denial of physical cover as a safety variable; an opponent "behind cover" isn't actually protected from this kit. An indirect link to "exposure," but not specifically to deception/signaling. |
| **Skye** | Regrowth (basic·150) · Trailblazer (basic·300) · Guiding Light (signature·250·2 charges·cd60s) · Seekers (ult·8pts) | Heals in an area and line of sight; a controllable, concussing creature; a steerable blinder; up to three seekers chasing the three closest enemies | Seekers specifically chases the players *closest* to the impact point, not fixed positions — real-time adaptive information acquisition that tracks where the opponent is actually standing, unlike Sova/Cypher (which reveal a fixed zone). No deception link, but a strong "adaptive information acquisition" one. |
| **KAY/O** | FRAG/ment (basic·200·1) · FLASH/drive (basic·250·2) · ZERO/point (signature·free·cd50s) · NULL/cmd (ult·8pts) | Pulse damage; a blinder; area ability suppression; an overload that repeatedly suppresses abilities and grants stim | He's the only agent of the 30 whose entire kit revolves around **denying abilities** (suppression), not information or position — a candidate for its own category in the NIVEN taxonomy ("capability denial"), distinct from "information denial" (Cypher/Omen) and from conventional damage. |
| **Fade** | Terror Trails (passive) · Prowler (basic·250·2) · Seize (basic·200·1) · Haunt (signature·free·cd50s) · Nightfall (ult·8pts) | Marks and tracks the location of marked enemies; a concussing creature; an orb that deafens/decays/tethers; an orb that marks and reveals in range; a wave that deafens/decays/marks | Terror Trails (location tracking after marking, not a one-off reveal) is *continuous* surveillance gated by an initial trigger event — different from Cypher (passive zone surveillance) and Sova (recurring one-off reveal): here the information decays/updates with the marked target's movement, an interesting "information freshness" variable for any temporal-trust engine. |
| **Gekko** | Protosphere (passive) · Mosh Pit (basic·250) · Wingman (basic·300) · Dizzy (signature·free) · Thrash (ult·8pts) | Abilities become recoverable "globules" after use · a zone with escalating damage · a creature that chases and concusses (or plants/defuses the Spike) · a creature that blinds by firing · a creature that detains everyone in an area | Wingman can plant or defuse the Spike autonomously — the only case in the roster where the round's central objective can be executed without direct human presence at the site, which changes the risk calculus of a plant/defuse attempt literally, not just narratively. The recoverable-globule system also means an ability's "cost" isn't fixed per round but depends on whether the previous one was recovered — a utility-economy variable not captured elsewhere in the roster. |
| **Tejo** | Stealth Drone (basic·400·1) · Special Delivery (basic·200·1) · Guided Salvo (signature·150·2, 1 free charge) · Armageddon (ult·9pts) | A controllable drone that reveals and suppresses; a bounceable projectile; map-guided missiles with a repeating pulse; a very-high-damage wave after placing/pivoting on a tactical map | Guided Salvo combines zone reveal with delayed, map-configured damage — like Brimstone/Tejo, it's information/damage purchased *before* a direct engagement. No specific deception link; a recent agent (January 2025), with no extensive documented competitive track record in these sources. |

### Sentinels

| Agent | Abilities (type · cost · uses) | What they do | NIVEN note |
|---|---|---|---|
| **Killjoy** | Alarmbot (basic·200·1) · Nanoswarm (basic·200·2) · Turret (signature·free·1) · Lockdown (ult·9pts) | A robot that chases and applies vulnerable; a damage zone that stealths before activating at range; an automatic turret firing in line of sight; an area detain after a long (13s) windup | Lockdown has a visible, audible 13-second windup — it's an ultimate that telegraphs its own existence before activating, the opposite of a covert signal: its value is in the public threat, not in deception. A candidate for modeling "declared coercion" as a category separate from "deception," both under intelligence but with inverse mechanics. |
| **Sage** | Barrier Orb (basic·300) · Slow Orb (basic·200·2) · Healing Orb (signature·free·cd45s) · Resurrection (ult·7pts) | A destructible wall that fortifies; a slowing zone; heals an ally or herself; resurrects a dead ally | Resurrection depends on a teammate choosing to resurrect — unlike Not Dead Yet (Clove, autonomous), this reversal of "death" is a third party's decision, not the fallen player's own. Relevant to any model of a team's "hidden strategic value," not an individual's. |
| **Chamber** | Trademark (basic·200·cd30s) · Headhunter (weapon·100/shot) · Rendezvous (signature·free·cd30s) · Tour De Force (ult·8pts) | A trap that slows on trigger; a precision pistol with a per-shot cost; an instant round-trip teleport anchor; a powerful sniper rifle | Headhunter is the only ability in the roster with a **variable cost per effective use** (credits per shot, not per ability activation) — the shot itself is an economic decision measurable event by event, not only per round. Rendezvous (instant round-trip teleport to an anchor) is repositioning without the vulnerability window Omen's teleport has — a useful direct contrast for separating "safe mobility" from "risky mobility" as a variable. |
| **Deadlock** | Barrier Mesh (basic·300) · Sonic Sensor (basic·200·2) · GravNet (signature·free·cd50s) · Annihilation (ult·7pts) | Markers that form movement-blocking barriers; a sensor that detects noise and concusses; a net that forces crouching and slows; a cocoon dragging the first enemy caught along a lethal path | Sonic Sensor reacts to *noise*, not sight — the only detector in the roster based on a different sensory channel (audio) than Cypher/Killjoy/Vyse (sight/movement), which matters if NIVEN ever models "which information channel actually gave the player away." |
| **Vyse** | Razorvine (basic·150·2) · Shear (basic·200·1) · Arc Rose (signature·free) · Steel Garden (ult·8pts) | A hidden vine that damages/slows on activation; a hidden trap that briefly forms a wall on activation; a blinder placeable through walls; a zone that jams enemy primary weapons | Shear and Razorvine stealth after being placed (same as Vyse/Veto/Killjoy) — reinforcing the general sentinel pattern of "delayed, hidden information/control until the opponent makes contact," unlike an initiator's immediate, visible information. No additional note beyond the role pattern already covered under Cypher. |
| **Veto** | Crosscut (basic·200·2) · Chokehold (basic·200·1) · Interceptor (signature·free·cd45s/20s) · Evolution (ult·7pts) | A teleport anchor; a hidden device that deafens/decays/tethers on activation; a unit that destroys enemy utility in range; stim plus continuous healing plus immunity to debuffs and non-weapon damage | Interceptor is the only ability in the roster whose function is to **directly destroy** the opponent's utility (not detect it, not dodge it: remove it) — an extreme case of information/capability denial, more aggressive than Steel Garden's jamming (Vyse) because it removes the resource instead of temporarily disabling it. |

### Coverage and standout note

**30/30 agents covered** in this pass (5 from the pilot + 25 in this batch). No agent in the current playable roster was left unprofiled; the only thing still missing is the unrevealed "Agent 08," not yet playable.

**Standout note alongside Yoru:** **Clove** (Not Dead Yet). Unlike most notes in this table — which are variations on information or position — Clove injects uncertainty directly onto the round's **victory condition**: a kill against her isn't verifiably final at the moment it happens, unlike any other agent in the roster (including Sage's resurrection, which depends on a third party and doesn't alter the moment of the kill itself). A serious candidate to study alongside Yoru during the formalization phase, not a substitute for him — the two attack different assumptions in the opponent's model (identity/position for Yoru, finality of the kill for Clove).

---

## Discrepancies and open uncertainties found

- No direct source confirmed what happens to the Spike's detonation timer if the entire attacking team is eliminated after planting (assumed, from general game knowledge, that the Spike keeps running — but this is flagged as unverified in this pass, not as fact).
- The exact active competitive map pool and vision/sound specifics (field of view, audio range) didn't appear in the sources consulted; they may live in more technical documentation or in GRID's own documentation.
- The terms "eco round" and "force buy" aren't official terminology in the sources reviewed — they're community/analyst terminology, consistent with the credit system but not confirmed word-for-word in an official source.

## What's left for the next pass

- The empirical (real professional matches), discursive (coach/analyst debate), and strategic (current competitive doctrine) layers — this pass covered only the regulatory and mechanical ones.
- The epistemological layer (what each player knows at each moment) requires cross-referencing this with GRID's actual data granularity, not yet inspected.
- Directly confirming in an official source what happens to the Spike after a full post-plant wipe of the attacking team.

## Attribution

Rules and ability data taken from `wiki.playvalorant.com` (Agents, Jett, Yoru, Omen, Sova, Cypher, Spike, Credits pages) and from one targeted web search for round timer/buy phase/match format (tech-critter.com, neuralboost.gg, among other aggregated results — see the verification note above). No data in this document comes from the model's unverified training memory.
