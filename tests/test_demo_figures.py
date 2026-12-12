import importlib.util
from fractions import Fraction
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "check_demo_figures.py"
SPEC = importlib.util.spec_from_file_location("check_demo_figures", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
CHECK_DEMO_FIGURES = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK_DEMO_FIGURES)


def test_fraction_text_preserves_exact_integer_pair():
    assert CHECK_DEMO_FIGURES.fraction_text([1, 320]) == "1 / 320"
    assert CHECK_DEMO_FIGURES.fraction_text(Fraction(9, 385)) == "9 / 385"


def test_percent_text_rounds_exact_ratios_half_up():
    assert CHECK_DEMO_FIGURES.percent_text([251, 505]) == "49.7%"
    assert CHECK_DEMO_FIGURES.percent_text([106, 505]) == "21.0%"
    assert CHECK_DEMO_FIGURES.percent_text([1, 8]) == "12.5%"
    assert CHECK_DEMO_FIGURES.percent_text([49, 400]) == "12.3%"


def test_approx_p_text_uses_four_decimal_places():
    assert CHECK_DEMO_FIGURES.approx_p_text([15148775776, 8639006660107]) == "p≈0.0018"


def test_check_page_reports_present_and_missing_fragments():
    results = CHECK_DEMO_FIGURES.check_page(
        "<p>49.7%</p>",
        [("present", "49.7%"), ("missing", "50.0%")],
    )

    assert results == [
        ("present", "49.7%", True),
        ("missing", "50.0%", False),
    ]


def test_check_page_ignores_whitespace_between_html_tags():
    assert CHECK_DEMO_FIGURES.check_page(
        '<span class="chip">north</span>\n<span class="chip">south</span>',
        [("sequence", '<span class="chip">north</span><span class="chip">south</span>')],
    ) == [
        (
            "sequence",
            '<span class="chip">north</span><span class="chip">south</span>',
            True,
        )
    ]