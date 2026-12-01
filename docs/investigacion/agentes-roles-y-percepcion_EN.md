*[Español](agentes-roles-y-percepcion.md) · English*

# Agents, roles, and perception: why the game is the way it is, and what people believe

**Project:** NIVEN — domain research, concept phase
**Document:** 03 (deepens 02)
**Date:** 2026-11-30
**Authorship:** research question, scope, and decisions by Anna Tchijova; prose by Claude (Anthropic).

---

## 0. Status and legend

Same legend as documents 01 and 02: **A/M/B** for confidence, **D/I** for documented vs. inferred. One additional rule for this document:

> **Opinion sources.** Reddit, VLR.gg, and other forums are cited as *evidence that an opinion exists and circulates*, not as evidence that it's a majority view or that it's true. None of these sources is a representative sample.

### Questions it answers

1. Why five players per team, and why four roles?
2. How do the roles complement each other, by design and in practice?
3. Which agents do people prefer, and how do player choices differ from professional-play choices?
4. What does the community think of each agent: who's loved, who's hated, what stereotypes circulate?
5. Which characters have the most developed narrative identity?
6. What of all this is useful to NIVEN?

---

## 1. Why five?

### 1.1 What Riot said and didn't say

No primary Riot statement justifying the main mode's 5v5 was found [A, on the absence in the sources reviewed]. What is documented is this:

- **Genre inheritance.** The game's original director, Joe Ziegler, said the team drew mainly on older tactical shooters like Counter-Strike 1.6 and Rainbow Six: Rogue Spear [A, D]. The five-per-team format comes from that tradition. The game describes itself as a character-based 5v5 tactical shooter [A, D].
- **Other sizes were tested.** Riot prototyped 3v3 and 7v7 modes [A, D]. On an alternate mode's 7v7, a developer said some players liked it, but it turned out too complicated to ship [A, D]. The concrete reason given for sticking with 5v5 in that mode was party size: the client allows parties of up to five, so a seven-player team forced mixing with strangers, and changing that required a lot of client work [A, D].

Reading **[I]**: the five doesn't come from a design argument specific to VALORANT. It's an inherited constraint that later design (roles, economy, maps) filled in around. This matters because many "reasons" circulating in the community are post-hoc rationalizations.

### 1.2 Why five works (this report's own argument, not Riot's)

These are inferences **[I, B]** from the documented design:

- **Four functions and one wildcard.** With four roles and five slots, a balanced composition covers the four functions and leaves one open spot to adapt to the map [M, D: this is the practical rule the community repeats]. With four players there'd be no wildcard; with six, the wildcard would stop being a strategic decision and become redundancy.
- **Team utility budget.** A scene analyst described agents and their utility as a single team power budget, of which each composition has more or less [A, D: Anderzz]. Team size sets the ceiling on that budget. Patch 11.08 cut almost every agent's utility precisely because the total budget was competing with gunplay [A, D].
- **Coordination load.** Implicit coordination between players (document 01, §3.14) gets harder as the team grows. Riot dropped 7v7 for complexity. Five looks like a practical equilibrium point, but no measurement proving it was found.

### 1.3 The game's other "fives" and "fours"

- **Four abilities per agent:** three own and one ultimate [M, D].
- **Five agents per role as a roster target.** A Riot developer said on Reddit that a 50-to-60-agent roster felt right, about five per role in his words. The goal was for the draft to work like Dota 2's: every piece unique, and if the favorite gets banned, others can fill the same strategic function [M, D: reported by Sportskeeda; exact date not given]. There are 30 playable agents today, so the roster is about halfway to that figure.
- **Five free starting agents.** New accounts start with five unlocked agents covering the four roles [A, D]. This skews the data: Riot acknowledged Sage's match presence was inflated partly because she was one of those five free agents [A, D].

---

## 2. Why four roles, and how do they complement each other?

### 2.1 The cycle the roles serve

In 2020, designer David Cole described the tactical cycle balance has to protect: **information → plan → execution**, and back around [A, D]. Each phase has to offer meaningful decisions at every skill level [A, D].

**[I]** correspondence between the cycle and the roles:

| Cycle phase (Riot) | Role that serves it | Mechanism |
|---|---|---|
| Information | **Initiator** | Recon, reveals |
| Information (defense) | **Sentinel** | Traps and alarms that warn |
| Plan | **Controller** | Decides what can and can't be seen |
| Execution | **Duelist** | Takes space and wins duels |
| Holding what's won | **Sentinel** | Anchors and guards flanks |

Riot never published this table. It's a reading that makes explicit how the roles are the tactical cycle's phases distributed among people.

### 2.2 How Riot designs an agent

- **The DNA process.** A game designer, a narrative writer, and a concept artist start from a seed, which can be a design, narrative, or diversity goal [A, D]. Example seeds: another Radiant, another duelist, or a world region represented by someone who lives there [A, D].
- **Starting from players.** Ryan "Morello" Scott, lead character designer, explained the team imagines certain players and designs agents to draw them into the game. It then evaluates what new strategies each agent would bring to competitive play [A, D]. He stated explicitly that the competitive ecosystem's health matters more [A, D].
- **Gaps in the experience.** For Clove, designer Dan Hardison explained they look for gaps in the player experience. They noticed aggressive controllers were lacking options and designed Clove around being willing to sacrifice herself to win fights [A, D].
- **Forced synergy.** On Killjoy, Morello noted her turret or Nanoswarm alone do little if the team doesn't leverage them [A, D]. It's deliberate complementarity design: the agent performs with the team, not alone.
- **Development time.** A new agent takes 10 to 14 months to design [A, D].

### 2.3 Design constraints with analytical consequences

- **Limited mobility to keep behavior predictable.** Ryan Cousart explained mobility's design space was always limited, because it breaks consistency, and that being able to predict movement matters [A, D]. With Neon, they wanted opponents to still be able to predict some of her intentions [A, D].
  **[I]** This is central for NIVEN: Riot designs the game so intent is legible from movement. Goal inference from routes (document 01, §3.3) is viable *by design*. And high-mobility agents (Jett, Neon, Raze, and the new Hush) are exactly the points where that legibility is least guaranteed.
- **Sharpness.** Riot evaluates whether each agent has clearly defined strengths and weaknesses relative to its peers [A, D]. An agent that doesn't meet design principles can get changes even when the data doesn't show an immediate problem [A, D].
- **The weapon is the protagonist.** Ziegler said they want the weapon to be the star, and for it to be the decisive way to end an engagement in 80% of interactions [A, D].
- **Patch 11.08 (October 2025)** reinforced that line with the widest agent rebalance in the game's history. It aimed to reinforce what Riot calls the "competitive dialogue," the round-by-round exchange between attackers and defenders [A, D]. Per the explanation, uncoordinated utility use sometimes matched the impact of coordinated plays [A, D].

### 2.4 How they complement each other in professional practice

**The official roles don't match the functional roles.** A study applied hierarchical clustering to professional compositions on Haven during VCT 2022 [A, D: Zhou, arXiv 2502.01250]:

- Roles do show up in the data: Astra, Omen, and Brimstone form one group, Chamber, Killjoy, and Cypher another [A, D].
- But **Viper and Sage cluster together** (space control), even though one is officially a controller and the other a sentinel [A, D].
- Duelists split into two groups: Phoenix and Reyna on one side, and **Jett, Neon, and Raze** on the other, as an aggressive, high-mobility group [A, D].
- Yoru, Sova, and Fade appear as isolated cases [A, D].
- The author notes the method doesn't establish balance thresholds [A, D].

**[I]** For profiling, the official role label is a coarse approximation. The useful profile is functional and derived from the data.

**Professional play's actual composition:**

- **Omen** was the most-picked agent at Champions 2026, with a 62.74% pick rate, present in the five most-played compositions [A, D]. In 2026 Stage 2 he had a 64.31% global average [A, D]. In 2025 he never dropped below 74% in the Pacific and hit 86% in China [A, D].
- **Double controller:** a common pattern in 2025, with Viper alongside Omen [A, D]. At Champions 2025 the trend shifted toward compositions with more controllers and duelists [M, D].
- **Neon** went from 17.45% in 2024 to 52.36% at Champions 2026 [A, D].
- **Pro opinions on controllers.** A Karmine Corp coaching assistant said the controllers used in competitive play perform better by utility volume [A, D]. A TYLOO player said that when building compositions it's almost always Omen, Astra, Viper, or Clove [A, D]. Miks, the 2026 controller, was picked only once in Stage 2 [A, D]. FrosT said Miks is good for showing creativity [A, D].

---

## 3. What do people prefer?

### 3.1 Ranked vs. professional play

Pick-rate figures vary a lot by site, since each defines them differently: per player, per match, per team, with or without a rank filter. They're only comparable within the same source.

| Source and filter | Most picked |
|---|---|
| Dot Esports, all ranks, November 4, 2026 | Clove 9.5%, Jett 8.9%, Reyna 8.8%, Chamber 8.3%, Sage 6.7% [A, D] |
| Valorant-spind via valking.gg, Platinum+, patch 13.10 | Chamber 30.4%, Clove 24.6%, Jett 19.4%, Reyna and Hush 17.8% [M, D] |
| Radiant, August 2026 | Jett 19.8%, the game's most-picked agent at that rank [M, D] |
| Champions 2026 (professional) | Omen 62.74%, Neon 52.36% [A, D] |

**The pro–ranked gap.** The same source shows Omen in 77% of Champions 2026 compositions, but at 8.4% in Platinum+ ranked [M, D]. A VLR user summed it up as Omen being "the anti-Clove" — an agent for pro play that underperforms in ranked [M, D, opinion].

**[I] Interpretation.** Everyday players pick agents that perform solo: Clove (can keep fighting after dying), Jett and Reyna (self-sufficient). Professionals pick agents that perform in coordination (Omen). Riot documented this as early as 2022: KAY/O was among the weakest in ranked at every rank, but a priority pick in professional play [A, D].

### 3.2 What people believe vs. what the data says

Riot published explicit perception-vs-data contrasts [A, D: *State of the Agents*, September 2022]:

| Agent | Riot's data | Player perception |
|---|---|---|
| Brimstone | Among the highest win rates at high ranks | Three times as many players think he's too weak as too strong |
| Sage | One of the best at every ranked tier | Fourth-weakest, per players |
| KAY/O | Weak in ranked, a priority pick in pro play | Surveys don't see her as weak |
| Phoenix | Third-strongest in solo-queue high-rank matches | No data |

Riot uses four lenses for balance: solo-queue win and pick rates, player perception (mainly surveys, plus social media), professional play, and design principles [A, D].

**A methodological detail with consequences.** VALORANT can have the same agent on both teams. So Riot doesn't use simple win rate: an agent picked in nearly every match would converge to 50%, since every win also entails a loss. It uses *non-mirror* win rate, which excludes those matches [A, D]. Riot also found a huge gap in presence and win rate between professional matches and Radiant-rank ones [A, D].

### 3.3 What got played the most

- Per Riot, Reyna was 2022's most-played agent, ahead of what the community expected, which bet on Chamber [A, D].
- In 2026 the roster grew with Miks (March) and Hush (October), the ninth duelist [A, D]. Hush is agent #31 in Riot's numbering: number 8 was never assigned [A, D].

---

## 4. What the community thinks

### 4.1 Reyna: the most polarizing case

- A Reddit thread argued Reyna is "unhealthy" for the game, because she turns matches into a toxic deathmatch: either she dominates or she performs very poorly [A, D, opinion].
- There's community consensus, per specialized press, that Reyna doesn't teach the systems and strategies other roles do [M, D].
- She's associated with players who instapick her and with smurfs at low ranks [A, D, opinion].
- At the same time, part of the community describes her as S-tier from the lowest rank to the highest [M, D].

**[I]** Reyna concentrates the design tension between individual and collective play. That she was 2022's most-played agent and simultaneously the most hated shows that usage preference and preference-as-teammate are distinct variables.

### 4.2 Jett: icon and stereotype

- The same toxicity threads pair Jett with Reyna; one comment summed it up as Reyna and Jett, then a big gap to everyone else [A, D, opinion].
- Early in the beta, streamers considered Jett selfish and non-viable. She later became the most-picked agent at international events [M, D].
- There's an Uppsala University thesis specifically on why professionals pick Jett [M, D: only the abstract could be read].

### 4.3 The "hated" and the "annoying"

- In Reddit threads, Iso, Reyna, and Neon appeared near the top of the most-hated list [M, D, opinion]. Cypher and Killjoy show up as "most annoying," mainly for their traps [M, D, opinion].
- Reaction to patch 11.08 was split. One player wrote that if they wanted to focus purely on shooting, they'd play Counter-Strike [A, D, opinion]. Some professionals, including TenZ, reacted well [M, D]. Others warned that removing recharging utility could damage the game's strategic identity [A, D].

### 4.4 Representation

- The academic community studied Clove as a non-binary character: a multimodal critical analysis of her trailer and accompanying article [A, D].
- A University of Jyväskylä thesis studies the characters' linguistic identity construction. Its author describes what it meant to see herself represented in a Turkish character [M, D].
- An Aalborg University paper notes the original roster broke from the typical profile: nine of the 18 characters were women, and each represented a different nationality [M, D].
- A Texas Tech thesis studies gender discrimination perceived by VALORANT's women players, linked to voice chat [M, D].

**[I] Gap relevant to NIVEN.** No public data was found on agent preferences in Game Changers compared to the main circuit. This can be measured directly with GRID data, which covers Game Changers 2025–2026.

---

## 5. The most narratively profiled characters

The narrative was revealed in fragments: cinematics, cosmetics, and agent voice lines [A, D].

- **The founders:** Brimstone and Viper are VALORANT Protocol numbers 1 and 2, both human and American [A, D]. Omen is number 3 [A, D].
- **Omen** is the character worked hardest as a mystery. He was an enigma until a 2024 cinematic explained part of the founders' story [A, D]. He's described as cynical, dark, and with a dark sense of humor [A, D].
- **Kingdom:** Brimstone, Viper, Omen, and Killjoy worked for this corporation, which controls Radianite [A, D].
- **Viper** has open relationships with Omen, Sage, and Reyna (animosity with the latter) the narrative never resolved [M, D].
- **Mirror Earth:** every match pits an agent against their double from the other Earth. Attackers come from Omega, defenders from Alpha [M, D].
- **Agent 8** remains unassigned [A, D].

**[I]** The most striking coincidence: the most-narrated characters (Omen, Viper, Brimstone) are controllers, and Omen is simultaneously the most mysterious character and the most-picked agent in professional play. No evidence that one causes the other was found. It's a coincidence worth noting, not a conclusion.

---

## 6. What's useful here for NIVEN

Everything below is **[I]**.

1. **The perception-vs-data gap is a theory-of-mind phenomenon.** Riot documents that players hold systematically wrong beliefs about agent strength. An opponent also holds beliefs about us that can be systematically wrong. NIVEN's counterintelligence doesn't just need to model what we reveal, but what the opponent probably *believes* from it. This document contributes the first empirical argument that those beliefs are wrong in predictable ways.
2. **Use non-mirror win rate.** NIVEN should adopt Riot's method. It applies to maps and economic states too, not just agents.
3. **Profile by function, not by label.** Zhou's composition clustering shows official roles don't describe well what an agent actually does in a composition.
4. **Information is in the deviation, not the constant.** If Omen shows up in two of every three compositions, a team picking him reveals nothing. What reveals the plan is the fifth agent, the wildcard, and any deviation from the dominant pattern. This is a measurable hypothesis with GRID's draft data.
5. **Legibility by design.** Riot restricts mobility so movement stays predictable. This supports the path recognizer as a premise, with one measurable exception: high-mobility duelists should have a higher (later) exposure index. This is hypothesis H6, added to document 01's set.
6. **Mains and one-tricks are predictability signals.** A player locked into a single agent is more predictable in composition, but not necessarily in plan. Both should be kept separate in the profile.
7. **Game Changers as untapped ground.** No public preference analyses exist for Game Changers. NIVEN can produce the first one with GRID data, with direct value for Cloud9 GC.

---

## 7. KNOWN_LIMITATIONS

1. **The main mode's 5v5 has no primary Riot justification** in the sources reviewed. Section 1.2 is this report's own argument.
2. **Pick-rate figures aren't comparable across sources**, since each site uses different definitions and filters. Several third-party sources are cited without auditing their methodology.
3. **Forum opinion isn't representative.** Reddit and VLR show an opinion exists, not how widespread it is. Riot's surveys, which would be representative, aren't public.
4. **The "five per role" statement** comes via a secondary outlet, with no exact date or link to the verified original comment.
5. **The academic theses** (Uppsala, Jyväskylä, Aalborg, and Texas Tech) are cited from their abstracts or excerpts. They weren't read in full.
6. **No Game Changers preference data** exists compared to the main circuit.

---

## 8. References

**Riot Games (primary sources)**
- Cole, D. (2020-06-26). How we balance VALORANT. https://playvalorant.com/en-us/news/dev/how-we-balance-valorant/
- Chang, B. and Palm, C. Trust the balance process: Data and insights. https://playvalorant.com/en-sg/news/dev/trust-the-balance-process-data-and-insights
- Goscicki, J. et al. (2022-09). State of the Agents – Sept. 2022. https://playvalorant.com/en-us/news/dev/state-of-the-agents-sept-2022/
- Co-Developing Neon & Zeri. https://playvalorant.com/en-us/news/dev/co-developing-neon-zeri/
- VALORANT Patch Notes 11.08. https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-11-08/
- VALORANT Patch Notes 13.09. https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-1309

**Developer interviews and statements (via press)**
- Dexerto: Valorant devs and the 3v3/7v7 modes. https://www.dexerto.com/valorant/valorant-devs-plans-new-modes-3v3-7v7-shorter-games-1517350/
- Talkesport: what sets VALORANT apart from CS:GO and Overwatch (Ziegler, Donlon). https://www.talkesport.com/news/riot-devs-talk-about-what-separates-valorant-from-csgo-and-overwatch/
- IOL / The Washington Post: Ziegler, one year in. https://www.iol.co.za/technology/gaming/one-year-in-valorant-is-changing-the-game-and-eyeing-new-platforms-2593489f-feea-4095-81e0-764f3e7ce54b
- ONE Esports: Morello on future agents. https://www.oneesports.gg/valorant/riot-on-future-valorant-agents-what-we-introduce-is-going-to-be-disruptive/
- ONE Esports: Neon's design. https://www.oneesports.gg/valorant/valorant-agent-design-neon-riot-games/
- Beebom: interview with Dan Hardison on Clove. https://beebom.com/exclusive-riot-dev-interview-clove-new-valorant-agent-design-gameplay/
- Sportskeeda: five agents per role and Dota 2 inspiration. https://sportskeeda.com/esports/valorant-as-agent-design-takes-inspiration-dota-2-riot-set-launch-5-agents-per-role
- GamingBible: win rates vs. perception (2022). https://gamingbible.com/news/valorant-devs-reveal-agents-highest-win-rates-20220914

**Pick-rate data**
- Dot Esports: ranked pick rates. https://dotesports.com/valorant/news/all-valorant-agent-pick-rates-in-ranked
- Valorant-spind: pro vs. ranked pick rates. https://www.valorant-spind.de/en/valorant-agenten-pickrates.html
- Turbosmurfs: female agents and pick rates. https://turbosmurfs.gg/article/valorant-female-agents
- THESPIKE.GG: Omen at Champions 2026. https://www.thespike.gg/valorant/news/the-shadow-king-of-vct-omen-continues-to-dominate-at-valorant-champions-2026/9077
- THESPIKE.GG: why Miks never entered the competitive meta. https://www.thespike.gg/valorant/news/a-flower-that-never-bloomed-why-miks-never-found-his-place-in-the-competitive-meta/8836
- Sheep Esports: Omen, Viper, and Sova dominate 2025 Stage 2. https://www.sheepesports.com/articles/valorant-omen-viper-and-sova-dominate-stage-2-ahead-of-champions-paris-2025/en
- The Loadout: Reyna, 2022's most-played agent. https://www.theloadout.com/valorant/riot-reveals-2022s-most-played-agent
- VLR.gg: Omen thread. https://www.vlr.gg/post/5084838/omen
- VLR.gg: Anderzz on patch 11.08. https://www.vlr.gg/post/5759992/anderzz-on-patch-11-08-anxiety-around-lack-of-gun-changes

**Community opinion**
- Dexerto: Reyna "unhealthy." https://dexerto.com/valorant/valorant-players-claim-reyna-is-unhealthy-for-first-person-shooter-2321026
- Dot Esports: the most toxic teammates' agents. https://dotesports.com/valorant/news/valorant-players-agree-their-most-toxic-teammates-main-these-2-agents
- Dot Esports: Reyna as a design failure. https://dotesports.com/?p=1245335
- ZLeague: the most hated agents. https://www.zleague.gg/theportal/valorant-agents-who-the-community-really-hates/
- Sportskeeda: the "most annoying" agent. https://sportskeeda.com/valorant/valorant-fans-share-most-annoying-agent-present-in-game
- Sportskeeda: reaction to patch 11.08. https://widgets.sportskeeda.com/valorant/how-touch-dev-team-valorant-patch-11-08-leaves-fans-fuming
- Dot Esports: developers address 11.08 rumors. https://dotesports.com/valorant/news/valorant-devs-address-patch-11-08-rumors

**Academic**
- Zhou, H. Beyond win rates: A clustering-based approach to character balance analysis in team-based games. https://arxiv.org/abs/2502.01250
- Decoding non-binary identity expression in VALORANT (Clove). https://www.atlantis-press.com/proceedings/irole-25/126023517
- Why do professional esports players choose characters… (Jett), Uppsala University. https://uu.diva-portal.org/smash/get/diva2:1976395/FULLTEXT01.pdf
- Character identity construction through language in VALORANT, University of Jyväskylä. https://jyx.jyu.fi/bitstreams/a8f8fd22-81a8-484d-bfed-9045064c504c/download
- Ghazzawi, M. (2023). We are VALORANT! We are Fighters!, Texas Tech. https://ttu-ir.tdl.org/bitstreams/6065468e-f7ee-48fa-92ae-88cd2e829d0e/download
- Where are all the female pros?, Aalborg University. https://projekter.aau.dk/projekter/files/473808580/final_draft_igen.pdf

**Narrative**
- Red Bull: agent lore and backstories. https://www.redbull.com/us-en/the-lore-and-character-backstories-of-valorant-agents
- Dot Esports: VALORANT's narrative. https://dotesports.com/?p=780965
- Hotspawn: the lore explained. https://www.hotspawn.com/valorant/guide/valorant-lore-explained
