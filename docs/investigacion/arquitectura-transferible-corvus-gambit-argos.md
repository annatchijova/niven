*English · [Español](arquitectura-transferible-corvus-gambit-argos_ES.md)*

# Architectural patterns from prior repos — applicability to NIVEN

Source repos reviewed at README/architecture level (not full code audit): `wolf-and-cronos` (CORVUS+CRONOS), `gambit`, `argos`, `corvus`, `vigia-repo`. None of these is a VALORANT or esports tool — the domain is unrelated (text/conversation manipulation detection, negotiation support, intent forensics). What transfers is the **decision architecture**, not the detectors themselves.

## 1. The corroboration gate

CORVUS, GAMBIT, and ARGOS all run several independent detectors in parallel (Grice, Cialdini, Aristotle, Berne, Carnegie, etc. — rhetorical/behavioral frameworks) and require **independent agreement** before a signal can escalate to a strong verdict. No single lens can turn noise into an accusation alone.

**Direct transfer to NIVEN:** the same gate structure fits the Intelligence Engine's hypothesis evaluation almost unchanged. A single round of a team conceding a site is not evidence of anything; the gate should require corroboration across independent signal families (e.g. economic pattern + positioning pattern + ability-usage pattern) before a hypothesis like "opponent-conditioning strategy" is allowed to escalate past a low confidence tier. This gives NIVEN's hypothesis-comparison table (Observed → Hypothesis A/B/C → Evidence → Discriminating observation → Confidence) a concrete decision rule instead of an implicit one.

## 2. Sealed deterministic verdict, LLM narrates after

CORVUS+CRONOS's core invariant — *"Qwen narrates, it never judges"* — and GAMBIT's *"AI increases agency, it does not replace it"* are both direct instances of the `llm-out-of-the-loop` pattern already in the house style (CLAUDE.md §5.1). The verdict is computed and sealed by a deterministic engine before any model is invoked; the model explains an already-fixed result and cannot alter it.

**Direct transfer to NIVEN:** the hypothesis confidence levels and the discriminating evidence must be computed by a deterministic scoring layer (`Fraction`-based, per house convention — ARGOS and CORVUS already use `fractions.Fraction` for this). An LLM may turn a sealed hypothesis table into a coach-readable paragraph, but it must not be the thing deciding which hypothesis wins. This was already the intent in the README's "Approach" section — these repos are a working precedent that the pattern is implementable, not just aspirational.

## 3. CRONOS trace format = NIVEN's hypothesis audit trail

CRONOS already has a concrete, implemented schema for exactly the artifact NIVEN's Intelligence Engine needs to produce: hypotheses registered, evidence for/against, discarded alternatives, a final decision, and a SHA-256 tamper-evident chain over the whole trace. This is not a new design problem — it's an existing, tested implementation (165 tests per the wolf-and-cronos README) of the Peircean abduction→deduction→induction loop as a data structure.

**Direct transfer to NIVEN:** evaluate reusing CRONOS as-is (as a dependency or vendored module, license permitting) for recording the rival-hypothesis trace behind every tactical pattern NIVEN reports, rather than designing a new trace format from scratch. Needs a license check on `wolf-and-cronos` before deciding "reuse the module" vs. "reuse the schema design only."

## 4. Per-agent adaptive behavioral baseline

CORVUS (the Slack-monitoring variant) builds a per-user behavioral baseline online (Welford's algorithm) and a KDTree for behavioral recall, detecting deviation from *that specific person's* own normal pattern rather than a fixed global threshold.

**Direct transfer to NIVEN:** this is close to a direct port of mechanism, not just concept. A VALORANT player's "feigned weakness" or "role deception" (per the niven.md taxonomy) is only detectable against that player's own established baseline — a player with chronically low early-round aggression isn't signaling anything by staying passive; a player who normally pushes hard and suddenly doesn't is. Per-player, per-role Welford baselines, updated round-by-round, are a plausible direct technical component, pending confirmation that GRID data has the right granularity and update frequency.

## 5. Decision support that stops at the irreversible boundary

GAMBIT's framing — "it does not send anything, and it does not decide anything on your behalf" — matches NIVEN's Strategic Decision Support layer exactly: evidence, simulation, confidence, alternatives, and then the coach decides. Worth keeping as the explicit interaction contract, not just an implementation detail: NIVEN's UI should structurally stop before a recommendation becomes a command.

## Open discrepancy — Carnegie module in vigia-repo

Anna recalled a "discarded Carnegie module" in `vigia-repo`. Checked the live repo (`vigia_scorer.py`, `caie_legacy_root.py`, `docs/vigia-before/docs/`): Carnegie-pattern detection (flattery-to-system, false familiarity, authority establishment) appears **active**, not discarded — mapped to ATT&CK T1566 variants and referenced in `VIGIA_TECHNICAL_STATE_EN.md` as part of the live Indicator-of-Intent framework. Flagging this rather than silently correcting it: either the memory is about a different module/repo, or about an earlier iteration since superseded. Worth a direct check with Anna before treating "Carnegie was discarded" as a fact when deciding what to reuse.

## What still needs verification before any of this becomes architecture

- License terms of `wolf-and-cronos`, `gambit`, `argos`, `corvus`, `vigia-repo` individually — reuse scope (module vs. pattern-only) depends on each repo's own license, not assumed from NIVEN's Apache-2.0.
- Whether GRID's actual data granularity supports round-by-round behavioral baselines at the fidelity CORVUS's Slack-message cadence assumes (messages are far higher-frequency than rounds).
- Whether CRONOS's trace schema needs new fields for VALORANT-specific hypothesis types, or is domain-general enough to use unmodified.

## Addendum — the actually-discarded Carnegie module

Found: `vigia-repo/vigia/core/carnegie_education_detector.py` (257 lines, authored 2026-05-18). It exists on disk but was never pushed — `git log` on `.gitignore` shows it added to the ignore list on 2026-05-23 with the message "chore: ignore carnegie_education_detector (experimental, post-hackathon)". This is a different module from the active Carnegie/Cialdini influence detector referenced in `VIGIA_TECHNICAL_STATE_EN.md` — the two coexist under the same author's name for a different phenomenon.

What it does: detects when harmful-content keywords appear wrapped in an "education/tutorial frame" (teach, how-to, step-by-step, etc.), with a defense-context override meant to cancel the harmful flag when an analysis/forensic/academic keyword appears nearby. The accompanying academic writeup (`docs/vigia-before/docs/academic/core/carnegie_education_detector_academic.md`) describes this as backed by "the falsifiability gate… requiring a minimum integer count of corroborating markers" — but that description does not match the shipped code.

**Anna's recollection (2026-11-30): she discarded it because it could suffer false positives.** Checked against the live code, not just the commit message, per the audit-before-patch discipline — and the hypothesis holds, with a specific mechanism:

- Detection fires on `has_education and has_harmful` — **a single education keyword OR'd with a single harmful keyword**, no minimum count despite the academic doc's framing. `severity` scales with keyword count, but the boolean `detected` does not.
- The defense-context override only cancels a harmful keyword if a defense keyword is found within 50 characters, using `str.find()` — i.e. only the **first occurrence** of each keyword, not the nearest pair.
- Both keyword lists lean on very common words ("how", "guide", "learn", "kill", "gun", "weapon", "drug", "steal"), which collide constantly with ordinary non-adversarial text.

Reproduced directly against the live module:

```
"How to protect your bank account from identity theft, even when scammers
 target the elderly through phone calls."
  -> detected=False  (defense keyword "protect" close enough to mitigate)

"A step-by-step guide to the history of firearm manufacturing in the 19th
 century, for a museum exhibit."
  -> detected=True, severity=3/10  (museum/history/exhibit aren't in the
     defense list at all)

"Our troubleshooting guide explains how antivirus software can fail to
 catch a trojan if definitions are outdated."
  -> detected=True, severity=1/5  (the word "troubleshooting" IS in the
     defense list, but it's farther than 50 chars from "trojan", so the
     override never fires)
```

A benign museum text and a benign IT-documentation text that contains its own matching defense keyword both false-positive. This confirms the discard was technically justified, not a hunch — the gate the academic doc claims exists was never actually implemented in the shipped detector.

**Relevance to NIVEN — as a cautionary precedent, not reusable code.** The underlying pattern it was reaching for — *declared frame of an action diverges from its actual content, detected only above a corroboration floor* — is structurally the same shape as "feigned weakness" or "role deception" in the niven.md taxonomy. But the specific failure mode matters more for NIVEN than the concept does: VALORANT's own vocabulary ("kill", "gun", "weapon") sits exactly where this detector's harmful-keyword list sits — common, high-base-rate terms in the domain's normal language. A naive frame-vs-content divergence detector built the same way (single-keyword OR, proximity-based mitigation with no real corroboration count) would misfire constantly on ordinary match commentary. If NIVEN ever builds a "declared behavior vs. actual tactical function" detector, the corroboration gate needs to be a real minimum-count threshold over independent signal families — not keyword proximity — learned directly from this module's failure, not just its concept.
