import pytest

from niven.narrator.fidelity import (
    NarrationFidelityError,
    VerifiedNarrator,
    check_no_invented_hits,
    check_quoted_p_values,
    check_zone_repetition_fidelity,
)

_VERDICT = {
    "question": "zone_repetition",
    "games": {
        "game-1": {
            "verdict": "evidence_of_clustering",
            "longest_streak_zone": "south",
            "longest_streak": 6,
        },
        "game-2": {"verdict": "ABSTAIN"},
    },
}

# The actual text a local Ollama model (hermes3:8b) produced in this
# project's own session, narrating the verdict above: it names the right
# game, but the wrong zone ("Norte" instead of "south"/"sur") and the wrong
# streak count ("siete" instead of 6) -- a real regression case, not a
# hypothetical one.
_HALLUCINATED_TEXT = (
    "En la mayoria de los partidos evaluados, los resultados no son "
    "significativamente distintos de lo que se esperaria por azar si solo uno "
    "de los sectores (Norte o Sur) ganara en cada ronda.\n\n"
    "Sin embargo, hay un juego (game-1) que muestra signos claros de "
    "repeticion de zonas. En este caso, el sector Norte aparece siete veces "
    "seguidas, lo que es algo mas alla de la simple prevision estadistica.\n\n"
    "Esto puede deberse a varios factores, pero el analisis no especula sobre "
    "la causa en el juego game-1."
)

_FAITHFUL_TEXT = (
    "Juego game-1: la zona south se repite 6 veces seguidas, mas de lo que "
    "el azar explicaria.\n\nJuego game-2: ABSTAIN, sin racha distinguible."
)


def test_catches_the_actual_hallucination_this_project_hit():
    result = check_zone_repetition_fidelity(_VERDICT, _HALLUCINATED_TEXT)
    assert not result.ok
    assert any("zone" in issue for issue in result.issues)
    assert any("streak length 6" in issue for issue in result.issues)


def test_passes_a_faithful_narration():
    result = check_zone_repetition_fidelity(_VERDICT, _FAITHFUL_TEXT)
    assert result.ok


def test_short_zone_word_does_not_false_positive_inside_an_unrelated_word():
    # "sur" (south) must not match inside "surgir" or "asegurar" -- the
    # exact false-positive this project's own check hit before switching to
    # word-boundary matching.
    text = "Juego game-1: norte aparece siete veces; esto puede surgir por azar."
    result = check_zone_repetition_fidelity(_VERDICT, text)
    assert not result.ok  # "sur" inside "surgir" must NOT count as a real mention


def test_a_background_sentence_naming_every_zone_does_not_count_for_a_specific_game():
    # The zone word has to appear in the paragraph that actually names the
    # game, not just somewhere in the document.
    text = (
        "En general, un equipo puede dominar la zona south o la zona north "
        "en cualquier ronda.\n\n"
        "El juego game-1 muestra una racha de siete, en la zona mid."
    )
    result = check_zone_repetition_fidelity(_VERDICT, text)
    assert not result.ok


# The actual second-run text from the same local model (hermes3:8b), this
# time correctly naming south/6 for the real hit, but adding a second,
# nonexistent finding -- a real regression case from this project's own
# live run, not a hypothetical one.
_INVENTED_EXTRA_HIT_TEXT = (
    "En uno de los partidos, la zona sur repitio 6 veces de fila. Esto es "
    "mucho mas probable que sucediera por azar, lo cual indica un fuerte "
    "patron de juego.\n\n"
    "Otro ejemplo fue con la zona norte, donde tambien se observaron "
    "estrechas correlaciones y repeticion de zonas de manera significativa."
)


def test_catches_an_invented_second_finding_not_in_the_verdict():
    result = check_no_invented_hits(_VERDICT, _INVENTED_EXTRA_HIT_TEXT)
    assert not result.ok
    assert any("north" in issue for issue in result.issues)


def test_does_not_flag_a_sentence_that_also_names_the_real_hit_zone():
    # This checker has no concept of negation -- it passes this sentence
    # because "south" (the real hit) is also named in it, not because it
    # understood "north ... no muestra". That's the documented limit of
    # the heuristic, not a claim this test should overstate.
    text = (
        "La zona north no muestra un patron significativo distinto del azar; "
        "la zona south, en cambio, repitio 6 veces."
    )
    result = check_no_invented_hits(_VERDICT, text)
    assert result.ok


def test_verified_narrator_raises_on_a_failing_narration():
    class FakeNarrator:
        def narrate(self, verdict, seal, language="es"):
            return _HALLUCINATED_TEXT

    with pytest.raises(NarrationFidelityError):
        VerifiedNarrator(FakeNarrator()).narrate(_VERDICT, {"sha256": "x"})


def test_verified_narrator_passes_through_a_faithful_narration():
    class FakeNarrator:
        def narrate(self, verdict, seal, language="es"):
            return _FAITHFUL_TEXT

    text = VerifiedNarrator(FakeNarrator()).narrate(_VERDICT, {"sha256": "x"})
    assert text == _FAITHFUL_TEXT


def test_other_question_types_pass_through_unchecked():
    class FakeNarrator:
        def narrate(self, verdict, seal, language="es"):
            return "anything at all"

    verdict = {"question": "site_concession"}
    text = VerifiedNarrator(FakeNarrator()).narrate(verdict, {"sha256": "x"})
    assert text == "anything at all"


def test_quoted_p_value_check_catches_a_fabricated_figure():
    """The exact failure a hosted model produced, reduced to a fixture.

    Every verdict label in this sentence is correct; only the number is
    invented -- which is why nothing keyed on labels or zone names noticed.
    """
    verdict = {
        "question": "utility_zone_bias",
        "zones": {"east": {"p_value": ["1196", "1000000000"], "verdict": "avoided_vs_field"}},
    }
    narration = "Zona east: Cloud9 evitó significativamente east (p-valor de 0.194)."

    result = check_quoted_p_values(verdict, narration)

    assert result.ok is False
    assert "0.194" in result.issues[0]


def test_quoted_p_value_check_accepts_the_sealed_reading_verbatim():
    verdict = {
        "question": "utility_zone_bias",
        "zones": {"east": {"p_value": ["1196", "1000000000"]}},
    }

    for narration in (
        "Zona east: p ≈ 1.1960e-06, por debajo del umbral.",
        "Zone east had a p-value of 1.1960e-06.",
        "east (p=1.1960e-06)",
    ):
        assert check_quoted_p_values(verdict, narration).ok is True, narration


def test_quoted_p_value_check_ignores_counts_rates_and_thresholds():
    """Only figures the prose presents *as* a p-value are checked."""
    verdict = {"question": "utility_zone_bias", "zones": {"east": {"p_value": ["1", "8"]}}}
    narration = (
        "Zona east: 246 casts propios de 1415, contra 1869 de 8090 del campo "
        "(17.4% frente a 23.1%), umbral corregido 1/60. El p-valor es 0.1250."
    )

    assert check_quoted_p_values(verdict, narration).ok is True


def test_a_narration_mentioning_no_p_value_passes():
    verdict = {"question": "utility_zone_bias", "zones": {"east": {"p_value": ["1", "8"]}}}

    assert check_quoted_p_values(verdict, "Cloud9 evitó east.").ok is True


def test_verified_narrator_checks_quoted_p_values_for_any_question_type():
    """The zone/streak rules stay zone_repetition-scoped; this one does not."""
    verdict = {
        "question": "utility_zone_bias",
        "zones": {"east": {"p_value": ["1196", "1000000000"]}},
    }

    class _FabricatingNarrator:
        def narrate(self, verdict, seal, language="es"):
            return "Zona east: p-valor de 0.194."

    with pytest.raises(NarrationFidelityError):
        VerifiedNarrator(_FabricatingNarrator()).narrate(verdict, {"sha256": "x"})


def test_a_correctly_worded_null_result_is_not_flagged_as_an_overclaim():
    """Real sentences a hosted model produced for an all-ABSTAIN verdict.

    Each contains a significance keyword while asserting its opposite. An
    earlier version flagged these, rejecting truthful narration -- and the
    docstring already promised it would not.
    """
    verdict = {"question": "zone_repetition", "games": {}}

    for sentence in (
        (
            "En la secuencia mid, south, north, north (6 plantas), tampoco hay "
            "diferencia significativa respecto a lo esperado al azar."
        ),
        "La zona norte no es significativa en esta partida.",
        "Zone mid was not significant against chance.",
        "No hay evidencia significativa de clustering en mid.",
    ):
        result = check_no_invented_hits(verdict, sentence)
        assert result.ok is True, f"false positive on: {sentence}"


def test_an_asserted_overclaim_is_still_flagged():
    """The failure the check was built for must keep failing."""
    verdict = {"question": "zone_repetition", "games": {}}
    narration = "Otro ejemplo fue con la zona norte, que se repitió de manera significativa."

    assert check_no_invented_hits(verdict, narration).ok is False
