"""Narrator backends: take a sealed verdict, return prose. Nothing else.

A backend must never be handed anything it could use to recompute or second-
guess the verdict -- only the already-sealed payload and its hash. The test
in `tests/test_narrator.py` swaps backends and asserts the verdict dict
passed in comes back byte-identical (via its own re-seal) after narration,
which is the concrete, checkable version of "narrating doesn't decide."
"""

from __future__ import annotations

from typing import ClassVar, Protocol

from niven.narrator.display import p_value_annotations
from niven.narrator.prompts import build_prompt


class Narrator(Protocol):
    def narrate(self, verdict: dict, seal: dict, language: str = "es") -> str: ...


class NullNarrator:
    """Deterministic, template-only narrator. No LLM, no network, no API cost.

    Exists for tests and for a demo path that works with zero API
    credentials. It renders exactly the fields the verdict already has --
    it cannot editorialize because it has no model generating free text.
    """

    _ZONE_TEMPLATES: ClassVar[dict[str, str]] = {
        "es": (
            "Zona {zone}: {n_rounds} rondas de defensa con plant, {n_early} tempranas"
            "{p_approx}. H4 (ruido): {h4}. H2 (ahorro de recursos): {h2}. "
            "H1 (debilidad): ABSTAIN -- {h1_reason}. "
            "H3 (condicionamiento): ABSTAIN -- {h3_reason}."
        ),
        "en": (
            "Zone {zone}: {n_rounds} defensive rounds with a plant, {n_early} early"
            "{p_approx}. H4 (noise): {h4}. H2 (resource saving): {h2}. "
            "H1 (weakness): ABSTAIN -- {h1_reason}. "
            "H3 (conditioning): ABSTAIN -- {h3_reason}."
        ),
    }

    _P_APPROX: ClassVar[dict[str, str]] = {
        "es": " (p ≈ {value}, lectura cosmetica)",
        "en": " (p ≈ {value}, cosmetic reading)",
    }

    _REPETITION_HIT: ClassVar[dict[str, str]] = {
        "es": "Partida {game_id}: {n_rounds} plants, {observed_runs} rachas{p_approx} -- {reason}",
        "en": "Game {game_id}: {n_rounds} plants, {observed_runs} runs{p_approx} -- {reason}",
    }
    _REPETITION_SUMMARY: ClassVar[dict[str, str]] = {
        "es": "{n_abstain} de {n_total} partidas: ABSTAIN (sin racha distinguible del azar).",
        "en": "{n_abstain} of {n_total} games: ABSTAIN (no streak distinguishable from chance).",
    }

    _UTILITY_ZONE: ClassVar[dict[str, str]] = {
        "es": "Zona {zone}: {focus_casts} casts propios vs {field_casts} del campo{p_approx} -- {verdict}",
        "en": "Zone {zone}: {focus_casts} own casts vs {field_casts} field casts{p_approx} -- {verdict}",
    }

    def narrate(self, verdict: dict, seal: dict, language: str = "es") -> str:
        question = verdict.get("question")
        if question == "site_concession":
            return self._narrate_site_concession(verdict, language)
        if question == "zone_repetition":
            return self._narrate_zone_repetition(verdict, language)
        if question == "utility_zone_bias":
            return self._narrate_utility(verdict, language)
        raise ValueError(f"NullNarrator doesn't know how to render question {question!r}")

    def _narrate_utility(self, verdict: dict, language: str) -> str:
        decimals = p_value_annotations(verdict)
        lines = []
        for zone, finding in sorted(verdict["zones"].items()):
            p_approx = (
                self._P_APPROX[language].format(value=decimals[zone]) if zone in decimals else ""
            )
            lines.append(
                self._UTILITY_ZONE[language].format(
                    zone=zone,
                    focus_casts=finding["focus_casts"],
                    field_casts=finding["field_casts"],
                    p_approx=p_approx,
                    verdict=finding["verdict"],
                )
            )
        return "\n".join(lines)

    def _narrate_site_concession(self, verdict: dict, language: str) -> str:
        template = self._ZONE_TEMPLATES[language]
        decimals = p_value_annotations(verdict)
        lines = []
        for zone, finding in sorted(verdict["zones"].items()):
            p_approx = (
                self._P_APPROX[language].format(value=decimals[zone]) if zone in decimals else ""
            )
            lines.append(
                template.format(
                    zone=zone,
                    n_rounds=finding["n_rounds"],
                    n_early=finding.get("n_early", "?"),
                    p_approx=p_approx,
                    h4=finding["h4_noise"],
                    h2=finding["h2_resource_saving"],
                    h1_reason=finding["h1_reason"],
                    h3_reason=finding["h3_reason"],
                )
            )
        return "\n".join(lines)

    def _narrate_zone_repetition(self, verdict: dict, language: str) -> str:
        # Every ABSTAIN game says essentially the same thing, so they're
        # collapsed into one count rather than one identical line each --
        # a fixed aggregation rule applied uniformly, not a per-request
        # editorial choice about which ABSTAINs matter more than others.
        decimals = p_value_annotations(verdict)
        hits = {
            gid: g for gid, g in verdict["games"].items() if g["verdict"] != "ABSTAIN"
        }
        lines = []
        for game_id, finding in sorted(hits.items()):
            p_approx = (
                self._P_APPROX[language].format(value=decimals[game_id])
                if game_id in decimals
                else ""
            )
            lines.append(
                self._REPETITION_HIT[language].format(
                    game_id=game_id,
                    n_rounds=finding["n_rounds"],
                    observed_runs=finding["observed_runs"],
                    p_approx=p_approx,
                    reason=finding["reason"],
                )
            )
        n_total = verdict["n_games_tested"]
        n_abstain = n_total - len(hits)
        lines.append(self._REPETITION_SUMMARY[language].format(n_abstain=n_abstain, n_total=n_total))
        return "\n".join(lines)


class AnthropicNarrator:
    """Narrates via a live call to the Claude API. Costs real API usage.

    Requires `ANTHROPIC_API_KEY` in the environment and the `anthropic`
    package installed (`pip install anthropic`) -- neither is a hard
    dependency of `niven` itself, so the import is deferred to construction
    time rather than module load time.
    """

    def __init__(self, model: str = "claude-sonnet-5", max_tokens: int = 1024) -> None:
        import anthropic  # deferred: only needed if this backend is actually used

        self._client = anthropic.Anthropic()
        self._model = model
        self._max_tokens = max_tokens

    def narrate(self, verdict: dict, seal: dict, language: str = "es") -> str:
        prompt = build_prompt(verdict, seal, language)
        response = self._client.messages.create(
            model=self._model,
            max_tokens=self._max_tokens,
            messages=[{"role": "user", "content": prompt}],
        )
        return "".join(block.text for block in response.content if block.type == "text")


class OpenAINarrator:
    """Narrates via a live call to the OpenAI API. Costs real API usage.

    Exists to make the project's own architectural claim checkable with a
    second, independent provider, not just a second model from the same
    vendor: see CLAUDE.md §5.1's own test -- "swapping the narrator backend
    ... must change only the wording, never the verdict, seal, or chain of
    custody." Requires `OPENAI_API_KEY` in the environment and the `openai`
    package, neither a hard dependency of `niven` unless this backend is
    actually constructed.
    """

    def __init__(self, model: str = "gpt-4.1", max_tokens: int = 1024) -> None:
        import openai  # deferred: only needed if this backend is actually used

        self._client = openai.OpenAI()
        self._model = model
        self._max_tokens = max_tokens

    def narrate(self, verdict: dict, seal: dict, language: str = "es") -> str:
        prompt = build_prompt(verdict, seal, language)
        response = self._client.chat.completions.create(
            model=self._model,
            max_completion_tokens=self._max_tokens,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content or ""
