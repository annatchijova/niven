import copy

from niven.engine.canonical import seal
from niven.narrator.backends import NullNarrator

_SAMPLE_VERDICT = {
    "question": "site_concession",
    "map": "lotus",
    "focus_team_name": "Leviatan",
    "early_threshold_seconds": 54,
    "total_defense_rounds_with_plant": 10,
    "zones": {
        "south": {
            "n_rounds": 10,
            "n_early": 6,
            "h4_noise": "ABSTAIN",
            "h4_reason": "not enough rounds",
            "h2_resource_saving": "ABSTAIN",
            "h2_reason": "H4 not ruled out",
            "h1_weakness": "ABSTAIN",
            "h1_reason": "no skill baseline",
            "h3_conditioning": "ABSTAIN",
            "h3_reason": "round value not classified",
        }
    },
}


def test_narrating_does_not_mutate_the_verdict():
    before = copy.deepcopy(_SAMPLE_VERDICT)
    seal_before = seal(_SAMPLE_VERDICT)

    NullNarrator().narrate(_SAMPLE_VERDICT, seal_before, language="es")

    assert _SAMPLE_VERDICT == before
    assert seal(_SAMPLE_VERDICT) == seal_before


def test_swapping_language_changes_only_the_wording_never_the_verdict():
    seal_value = seal(_SAMPLE_VERDICT)

    text_es = NullNarrator().narrate(_SAMPLE_VERDICT, seal_value, language="es")
    text_en = NullNarrator().narrate(_SAMPLE_VERDICT, seal_value, language="en")

    assert text_es != text_en  # wording actually differs
    assert "ABSTAIN" in text_es and "ABSTAIN" in text_en  # the verdict's labels survive either way
    # and the verdict itself was never touched by either call
    assert seal(_SAMPLE_VERDICT) == seal_value


def test_null_narrator_never_invents_a_verdict_the_input_does_not_have():
    text = NullNarrator().narrate(_SAMPLE_VERDICT, seal(_SAMPLE_VERDICT), language="en")
    assert "evidence_against" not in text  # the sample has no such finding
    assert "south" in text
