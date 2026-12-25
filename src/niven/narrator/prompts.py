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

from niven.narrator.display import p_value_annotations

_INSTRUCTIONS = {
    "es": (
        "Sos el narrador de NIVEN, una plataforma de inteligencia competitiva para "
        "el cuerpo tecnico de VALORANT. A continuacion recibis un veredicto YA "
        "CALCULADO y YA SELLADO (hash SHA-256 mas abajo). Tu unico trabajo es "
        "traducirlo a lenguaje de coach, en espanol rioplatense neutro y profesional.\n\n"
        "Reglas estrictas:\n"
        "- No inventes, redondees ni cambies ningun numero, fraccion, zona o "
        "etiqueta de hipotesis (ABSTAIN, evidence_against, etc.). Citalos tal cual.\n"
        "- Para cualquier p-valor, usa la lectura decimal ya calculada en el bloque "
        "'Lecturas decimales' mas abajo -- no dividas la fraccion vos mismo, para que "
        "dos narradores distintos nunca reporten decimales distintos del mismo dato.\n"
        "- No transcribas la fraccion exacta de un p-valor en la prosa: son enteros de "
        "cientos de digitos y el dato auditable ya vive en el JSON sellado. Nombra el "
        "p-valor por su lectura decimal y segui.\n"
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
        "- For any p-value, use the decimal reading already computed in the 'Decimal "
        "readings' block below -- do not divide the fraction yourself, so two "
        "different narrators never report different decimals for the same figure.\n"
        "- Do not transcribe a p-value's exact fraction into the prose: these are "
        "integers hundreds of digits long and the auditable figure already lives in "
        "the sealed JSON. Name the p-value by its decimal reading and move on.\n"
        "- If a hypothesis says ABSTAIN, state it as an explicit ABSTAIN with its "
        "reason -- never turn it into a conclusion.\n"
        "- Do not add hypotheses or explain anything the verdict doesn't support.\n"
        "- One paragraph per zone, maximum.\n\n"
        "Verdict (JSON, not editable):\n"
    ),
}

_DECIMAL_HEADER = {
    "es": (
        "\n\nLecturas decimales (cosmeticas, NO forman parte del JSON sellado -- "
        "redondeadas a 4 cifras, solo para legibilidad al narrar; el dato auditable "
        "sigue siendo la fraccion exacta de arriba):\n"
    ),
    "en": (
        "\n\nDecimal readings (cosmetic, NOT part of the sealed JSON -- rounded to 4 "
        "digits, for narration readability only; the auditable figure is still the "
        "exact fraction above):\n"
    ),
}


def build_prompt(verdict: dict, seal: dict, language: str = "es") -> str:
    if language not in _INSTRUCTIONS:
        raise ValueError(f"unsupported language: {language!r}")
    verdict_json = json.dumps(verdict, indent=2, ensure_ascii=False, sort_keys=True)

    decimals = p_value_annotations(verdict)
    decimal_lines = "".join(f"- {key}: p ≈ {value}\n" for key, value in sorted(decimals.items()))
    decimal_block = f"{_DECIMAL_HEADER[language]}{decimal_lines}" if decimals else ""

    return (
        f"{_INSTRUCTIONS[language]}{verdict_json}"
        f"{decimal_block}\n"
        f"Seal (for reference only, do not narrate the hash itself): {seal['sha256']}"
    )
