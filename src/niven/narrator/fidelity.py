"""Post-hoc fidelity check: does the narrated text actually say what the sealed verdict says.

The seal guarantees the *verdict* can't be tampered with. It guarantees
nothing about the *prose* describing it -- a weak model can narrate a
sealed, untouched verdict and still get a fact wrong. Confirmed in this
project's own session: a local Ollama model (hermes3:8b), told explicitly
to quote figures exactly, narrated a real finding as "zona Norte ... siete
veces" when the sealed verdict says zone "south", a streak of 6. The seal
was unchanged; the sentence was still wrong.

This module does NOT attempt general fact-checking of free text -- that's
an NLI problem this project has no model or budget for, and claiming
otherwise would be its own kind of overclaiming. It checks exactly the
narrow, concrete thing this project's own failure showed is needed: for
every hit this verdict reports, does the narrated text contain *some*
mention of the right zone (in Spanish or English) and the right streak
length (as a digit or a spelled-out number)? Silence about a hit isn't
flagged (a narrator choosing brevity is fine); a hit's zone or number
being *missing* when the text is clearly narrating that specific game is
the one thing this checks for, because that's what actually went wrong.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

_ZONE_SYNONYMS = {
    "south": ["south", "sur"],
    "mid": ["mid", "medio", "central", "centro"],
    "north": ["north", "norte"],
}

_NUMBER_WORDS = {
    0: ["cero", "zero"],
    1: ["uno", "una", "one"],
    2: ["dos", "two"],
    3: ["tres", "three"],
    4: ["cuatro", "four"],
    5: ["cinco", "five"],
    6: ["seis", "six"],
    7: ["siete", "seven"],
    8: ["ocho", "eight"],
    9: ["nueve", "nine"],
    10: ["diez", "ten"],
    11: ["once", "eleven"],
    12: ["doce", "twelve"],
}


def _mentions(text: str, number: int) -> bool:
    text_lower = text.lower()
    if re.search(rf"\b{number}\b", text_lower):
        return True
    return any(word in text_lower for word in _NUMBER_WORDS.get(number, []))


def _mentions_zone(text: str, zone: str) -> bool:
    # Word-boundary match, not plain substring: "sur" (south) is a short
    # Spanish word that turns up constantly as a false positive inside
    # unrelated words -- "surgir", "asegurar", "recursos" -- which plain
    # `in` matching caught in exactly this project's own test text.
    text_lower = text.lower()
    synonyms = _ZONE_SYNONYMS.get(zone, [zone])
    return any(re.search(rf"\b{re.escape(syn)}\b", text_lower) for syn in synonyms)


@dataclass
class FidelityResult:
    ok: bool
    issues: list[str] = field(default_factory=list)


def _paragraphs_mentioning(text: str, needle: str) -> list[str]:
    paragraphs = re.split(r"\n\s*\n", text)
    return [p for p in paragraphs if needle in p]


_SIGNIFICANCE_KEYWORDS = [
    "significativ",  # covers significativo/significativa/significativamente
    "significant",
    "clustering",
    "patron",
    "pattern",
    "racha",
    "streak",
]
_SENTENCE_SPLIT = re.compile(r"[.\n]")

# A negated significance word is a null result stated correctly, not an
# overclaim: "tampoco hay diferencia significativa" and "wasn't significant"
# both contain the keyword while asserting its opposite. Without this, the
# check rejects truthful narration -- observed against a hosted model, which
# described an ABSTAIN game as "tampoco hay diferencia significativa" and was
# flagged for it, contradicting this module's own documented behaviour.
#
# The trade-off is deliberate and stated: a negated *overclaim* ("no se puede
# descartar que north sea significativa") now slips through. Failing open on
# that rare construction beats rejecting every correctly-worded null result,
# because a gate that rejects valid work is a gate maintainers learn to ignore.
_NEGATION_MARKERS = [
    "tampoco",
    "sin diferencia",
    "sin evidencia",
    "no hay",
    "no se",
    "no es",
    "no son",
    "no fue",
    "no resulta",
    "no significativ",
    "not significant",
    "no significant",
    "nothing significant",
    "wasn't",
    "was not",
    "isn't",
    "is not",
    "ningun",
    "ningún",
]


def _denies_significance(sentence_lower: str) -> bool:
    return any(marker in sentence_lower for marker in _NEGATION_MARKERS)


def check_no_invented_hits(verdict: dict, narrated_text: str) -> FidelityResult:
    """Flags a sentence that claims significance for a zone with no matching hit.

    Caught live, in this project's own session, on a *second* run of the
    same local model that got the first bug right: it correctly named
    "south" and "6" for the real hit, then added "otro ejemplo fue con la
    zona norte ... de manera significativa" -- a second finding that does
    not exist in the sealed verdict. `check_zone_repetition_fidelity`
    above only checks that real hits are described correctly; it has
    nothing to say about an invented extra one, which is exactly the gap
    this function exists to close.

    Heuristic and sentence-scoped, not a general claim-verifier: it flags
    a sentence that pairs a non-hit zone name with an *asserted*
    significance keyword. A sentence that discusses a non-hit zone without
    claiming significance for it ("north wasn't distinguishable from
    chance", "tampoco hay diferencia significativa") is not flagged -- see
    `_NEGATION_MARKERS`, which exists because an earlier version promised
    that in this docstring and did not implement it, and consequently
    rejected a truthful narration of an ABSTAIN game. This catches the
    specific shape of overclaim this project actually observed, not every
    way a model could misdescribe a null result.
    """
    hit_zones = {
        finding["longest_streak_zone"]
        for finding in verdict.get("games", {}).values()
        if finding.get("verdict") == "evidence_of_clustering"
    }
    all_zones = set(_ZONE_SYNONYMS)
    non_hit_zones = all_zones - hit_zones

    issues = []
    for sentence in _SENTENCE_SPLIT.split(narrated_text):
        sentence_lower = sentence.lower()
        has_significance_word = any(kw in sentence_lower for kw in _SIGNIFICANCE_KEYWORDS)
        if not has_significance_word or _denies_significance(sentence_lower):
            continue
        for zone in non_hit_zones:
            if _mentions_zone(sentence, zone) and not any(
                _mentions_zone(sentence, hz) for hz in hit_zones
            ):
                issues.append(
                    f"sentence claims significance for zone '{zone}', which has no "
                    f"matching 'evidence_of_clustering' entry in the verdict: {sentence.strip()!r}"
                )

    return FidelityResult(ok=not issues, issues=issues)


def check_zone_repetition_fidelity(verdict: dict, narrated_text: str) -> FidelityResult:
    """Checks every `evidence_of_clustering` hit's zone and streak length appear in the text.

    Checked *within whichever paragraph actually names the game*, not
    anywhere in the whole document -- a generic background sentence that
    happens to list every zone name ("Norte o Sur...") would otherwise
    satisfy the zone check by accident, without the text ever correctly
    stating which zone *this specific hit* concerns. Falls back to the
    whole text only when the game isn't named anywhere, which is itself
    a weaker, best-effort check and is noted as such in the issue text.
    """
    issues = []
    for game_id, finding in verdict.get("games", {}).items():
        if finding.get("verdict") != "evidence_of_clustering":
            continue
        zone = finding["longest_streak_zone"]
        streak = finding["longest_streak"]

        relevant_paragraphs = _paragraphs_mentioning(narrated_text, game_id)
        if relevant_paragraphs:
            scope = "\n".join(relevant_paragraphs)
            scope_note = ""
        elif _mentions_zone(narrated_text, zone):
            # Can't localize by game id, but the zone shows up somewhere in the
            # text at all -- best-effort fallback to the whole document.
            scope = narrated_text
            scope_note = " (checked against the whole text: game id wasn't found anywhere)"
        else:
            # Can't localize AND the zone never appears at all -- most likely
            # this game was simply never narrated, which isn't a fidelity
            # violation (brevity is fine).
            continue

        if not _mentions_zone(scope, zone):
            issues.append(
                f"game {game_id}: text doesn't mention zone '{zone}' (or its ES/EN "
                f"synonyms) in the part of the text naming this game{scope_note}"
            )
        if not _mentions(scope, streak):
            issues.append(
                f"game {game_id}: text doesn't mention the streak length {streak} "
                f"(digit or spelled-out) in the part of the text naming this game{scope_note}"
            )

    return FidelityResult(ok=not issues, issues=issues)


# "p", then an optional -valor/-value, then an optional connector, then the
# number. Anchored on `p` with a word boundary so a stray "p" inside another
# word can't start a match, and deliberately narrow: this only looks at
# figures the prose *presents as a p-value*, never at counts, rates, or
# thresholds, which are legitimately other numbers.
_QUOTED_P_VALUE = re.compile(
    r"\bp(?:[-\s]?(?:valor|value))?\s*(?:de|of)?\s*[=:≈~]?\s*"
    r"(\d+\.\d+(?:[eE][+-]?\d+)?)",
    re.IGNORECASE,
)


def check_quoted_p_values(verdict: dict, narrated_text: str) -> FidelityResult:
    """Every figure the prose presents as a p-value must be one the verdict carries.

    This is the check that would have caught, automatically, the failure
    that prompted it. Narrating a `utility_zone_bias` verdict through a
    hosted model, the prose reported "p-valor de 0.194" for a zone whose
    sealed p-value is 1.196e-06, and 0.600 and 0.399 for two more -- three
    fabricated figures, each paired with the *correct* verdict label, so
    nothing keyed on labels or zone names would notice. The root cause was
    upstream (`niven.narrator.display` matched no field for this engine's
    shape, so the prompt's decimal block was empty while the instructions
    still pointed at it, leaving the model a hundred-digit fraction to
    divide by hand). That is fixed, but a prompt bug being the cause is
    exactly why the output needs its own check: the next cause will be
    different.

    Compares against `p_value_annotations`' display readings, since those
    are what the prompt hands the model and what it is told to quote.
    Silence is not flagged -- a narration that mentions no p-value at all
    passes, same as the other checks here.
    """
    from niven.narrator.display import p_value_annotations

    allowed = {reading.lower() for reading in p_value_annotations(verdict).values()}

    issues = []
    for match in _QUOTED_P_VALUE.finditer(narrated_text):
        quoted = match.group(1)
        if quoted.lower() not in allowed:
            issues.append(
                f"narration presents {quoted!r} as a p-value, which is not among the "
                f"verdict's sealed readings {sorted(allowed)}"
            )
    return FidelityResult(ok=not issues, issues=issues)


class NarrationFidelityError(RuntimeError):
    def __init__(self, result: FidelityResult) -> None:
        super().__init__("; ".join(result.issues))
        self.result = result


class VerifiedNarrator:
    """Wraps any Narrator; raises instead of returning a narration that fails the check.

    The zone- and streak-level rules are `zone_repetition`-shaped and are
    applied only to that question: `check_no_invented_hits` reads hits out
    of `verdict["games"]` with verdict "evidence_of_clustering", so running
    it against another engine's payload would find no hits, treat every
    zone as a non-hit, and flag truthful sentences. That is a real trap --
    this project walked into it once while auditing its own narrator -- so
    the dispatch below is deliberate and the scope limit is not an
    oversight.

    `check_quoted_p_values` is question-agnostic by construction (it
    compares against whatever readings the verdict carries) and so runs for
    every question type that has any. A `question` with no rule at all
    still passes through unchecked, which remains a scope limit rather
    than a guarantee.
    """

    def __init__(self, inner) -> None:
        self._inner = inner

    def narrate(self, verdict: dict, seal: dict, language: str = "es") -> str:
        text = self._inner.narrate(verdict, seal, language)
        issues = check_quoted_p_values(verdict, text).issues
        if verdict.get("question") == "zone_repetition":
            issues += check_zone_repetition_fidelity(verdict, text).issues
            issues += check_no_invented_hits(verdict, text).issues
        if issues:
            raise NarrationFidelityError(FidelityResult(ok=False, issues=issues))
        return text
