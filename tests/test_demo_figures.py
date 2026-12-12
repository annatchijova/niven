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
        '<p data-demo-card="north">49.7%</p>',
        [("north", "present", "49.7%"), ("north", "missing", "50.0%")],
    )

    assert results == [
        ("present", "49.7%", True),
        ("missing", "50.0%", False),
    ]


def test_check_page_ignores_whitespace_between_html_tags():
    assert CHECK_DEMO_FIGURES.check_page(
        '<div data-demo-card="run"><span class="chip">north</span>\n<span class="chip">south</span></div>',
        [("run", "sequence", '<span class="chip">north</span><span class="chip">south</span>')],
    ) == [
        (
            "sequence",
            '<span class="chip">north</span><span class="chip">south</span>',
            True,
        )
    ]


def test_wrong_team_cannot_supply_another_teams_count():
    html = (
        '<div data-demo-card="c9">9 off-economy buys</div>'
        '<div data-demo-card="gc">0 off-economy buys</div>'
    )
    assert CHECK_DEMO_FIGURES.check_page(html, [("c9", "buys", "0 off-economy buys")]) == [
        ("buys", "0 off-economy buys", False)
    ]


def test_duplicate_card_and_css_value_cannot_verify_a_figure():
    card = '<div data-demo-card="north" style="width:49.7%">149.7%</div>'
    check = CHECK_DEMO_FIGURES.check_page
    assert check(card, [("north", "rate", "49.7%")]) == [("rate", "49.7%", False)]
    assert check(card * 2, [("north", "rate", "149.7%")]) == [("rate", "149.7%", False)]
