"""Builds the fixed-figures prompt handed to whichever LLM narrates a verdict.

The architectural rule this module exists to enforce (see CLAUDE.md §5.1 and
`docs/investigacion/dominio-hackathon-y-perfilamiento.md` item 11 of the
offering inventory): the model receives an already-sealed, already-computed
verdict and is told explicitly not to alter any figure in it. It narrates;
it does not decide. Swapping the backend that renders this prompt must only
change wording, never a number, a hypothesis label, or an ABSTAIN.
"""

from __future__ import annotations

import json

_INSTRUCTIONS = {
    "es": (
        "Sos el narrador de NIVEN, una plataforma de inteligencia competitiva para "
        "el cuerpo tecnico de VALORANT. A continuacion recibis un veredicto YA "
        "CALCULADO y YA SELLADO (hash SHA-256 mas abajo). Tu unico trabajo es "
        "traducirlo a lenguaje de coach, en espanol rioplatense neutro y profesional.\n\n"
        "Reglas estrictas:\n"
        "- No inventes, redondees ni cambies ningun numero, fraccion, zona o "
        "etiqueta de hipotesis (ABSTAIN, evidence_against, etc.). Citalos tal cual.\n"
        "- Si una hipotesis dice ABSTAIN, decilo como ABSTAIN explicito con su razon "
        "-- nunca lo conviertas en una conclusion.\n"
        "- No agregues hipotesis ni expliques algo que el veredicto no sostiene.\n"
        "- Maximo un parrafo por zona.\n\n"
        "Veredicto (JSON, no editable):\n"
    ),
    "en": (
        "You are NIVEN's narrator, a competitive-intelligence platform for VALORANT "
        "coaching staff. Below is a verdict that is ALREADY COMPUTED and ALREADY "
        "SEALED (SHA-256 hash below). Your only job is to translate it into coaching "
        "language, in professional, plain English.\n\n"
        "Strict rules:\n"
        "- Do not invent, round, or change any number, fraction, zone, or hypothesis "
        "label (ABSTAIN, evidence_against, etc.). Quote them as given.\n"
        "- If a hypothesis says ABSTAIN, state it as an explicit ABSTAIN with its "
        "reason -- never turn it into a conclusion.\n"
        "- Do not add hypotheses or explain anything the verdict doesn't support.\n"
        "- One paragraph per zone, maximum.\n\n"
        "Verdict (JSON, not editable):\n"
    ),
}


def build_prompt(verdict: dict, seal: dict, language: str = "es") -> str:
    if language not in _INSTRUCTIONS:
        raise ValueError(f"unsupported language: {language!r}")
    verdict_json = json.dumps(verdict, indent=2, ensure_ascii=False, sort_keys=True)
    return (
        f"{_INSTRUCTIONS[language]}{verdict_json}\n\n"
        f"Seal (for reference only, do not narrate the hash itself): {seal['sha256']}"
    )
