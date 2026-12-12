"""Check that the curated demo figures still match the local licensed dataset.

This read-only check recalculates the values displayed by the static page. It
does not rewrite the page; the narrator exhibit is a historical record and is
intentionally excluded because it cannot be regenerated deterministically.
"""

from __future__ import annotations

import argparse
from collections.abc import Iterable, Sequence
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction
from html.parser import HTMLParser
from pathlib import Path

import duckdb

from niven.data.paths import niven_db_path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PAGE = ROOT / "demo" / "index.html"
RETRACTED_SERIES_ID = "2833563"
RETRACTED_SEQUENCE = (
    "north",
    "north",
    "mid",
    "north",
    "north",
    "south",
    "south",
    "south",
    "south",
    "south",
    "south",
)

Ratio = Fraction | Sequence[str | int]
Expectation = tuple[str, str, str, str]
CheckResult = tuple[str, str, bool]


def _fraction(value: Ratio) -> Fraction:
    if isinstance(value, Fraction):
        return value
    return Fraction(int(value[0]), int(value[1]))


def fraction_text(value: Ratio) -> str:
    """Format an exact ratio as it appears in the demo's stat labels."""
    if isinstance(value, Fraction):
        numerator, denominator = value.numerator, value.denominator
    else:
        numerator, denominator = value
    return f"{numerator} / {denominator}"


def percent_text(value: Ratio) -> str:
    """Format a ratio as a one-decimal percentage without binary floats."""
    ratio = _fraction(value)
    percent = (Decimal(ratio.numerator) * 100 / Decimal(ratio.denominator)).quantize(
        Decimal("0.1"), rounding=ROUND_HALF_UP
    )
    return f"{percent:.1f}%"


def approx_p_text(value: Ratio) -> str:
    """Format a p-value using the demo's four-decimal display convention."""
    ratio = _fraction(value)
    approximation = (Decimal(ratio.numerator) / Decimal(ratio.denominator)).quantize(
        Decimal("0.0001"), rounding=ROUND_HALF_UP
    )
    return f"p≈{approximation:.4f}"


class DemoCards(HTMLParser):
    """Collect displayed text and sequence chips from marked demo containers."""

    def __init__(self):
        super().__init__()
        self.cards = {}
        self.duplicates = set()
        self.duplicate_fields = set()
        self.card = None
        self.stack = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        key = attrs.get("data-demo-card")
        if key is not None:
            if self.card is not None:
                raise ValueError("nested demo cards")
            if key in self.cards:
                self.duplicates.add(key)
            self.cards[key] = {}
            self.card = key
        if self.card is None or tag in {
            "area", "base", "br", "col", "embed", "hr", "img", "input",
            "link", "meta", "param", "source", "track", "wbr",
        }:
            return
        field = attrs.get("data-demo-field")
        if field is not None:
            if field in self.cards[self.card]:
                self.duplicate_fields.add((self.card, field))
            self.cards[self.card][field] = []
        elif self.stack:
            field = self.stack[-1][2]
        self.stack.append((tag, attrs, field))

    def handle_endtag(self, tag):
        if self.stack and self.stack[-1][0] == tag:
            self.stack.pop()
            if not self.stack:
                self.card = None

    def handle_data(self, data):
        if not self.stack or any(
            tag in {"script", "style", "template"} or "hidden" in attrs
            for tag, attrs, _ in self.stack
        ):
            return
        text = " ".join(data.split())
        _, attrs, field = self.stack[-1]
        if text and field is not None:
            self.cards[self.card][field].append((attrs.get("class", ""), text))


def check_page(html: str, expectations: Iterable[Expectation]) -> list[CheckResult]:
    """Check each expected figure within one uniquely marked container."""
    page = DemoCards()
    page.feed(html)
    page.close()
    results = []
    for card, field, label, fragment in expectations:
        nodes = page.cards.get(card, {}).get(field, [])
        if fragment.startswith('<span class="chip'):
            actual = "".join(
                f'<span class="{classes}">{text}</span>'
                for classes, text in nodes if "chip" in classes.split()
            )
            found = actual == fragment
        else:
            found = " ".join(text for _, text in nodes) == fragment
        unique = card not in page.duplicates and (card, field) not in page.duplicate_fields
        results.append((label, fragment, bool(nodes and found and unique)))
    return results


def _sequence_fragment(sequence: Sequence[str]) -> str:
    from niven.engine.zone_repetition import longest_run

    streak_zone, streak_length = longest_run(tuple(sequence))
    streak_start = next(
        index
        for index in range(len(sequence) - streak_length + 1)
        if sequence[index : index + streak_length] == [streak_zone] * streak_length
    )
    spans = []
    for index, zone in enumerate(sequence):
        css_class = "chip streak" if streak_start <= index < streak_start + streak_length else "chip"
        spans.append(f'<span class="{css_class}">{zone}</span>')
    return "".join(spans)


def demo_expectations(con: duckdb.DuckDBPyConnection) -> list[Expectation]:
    """Recalculate every data-backed figure that the curated page displays."""
    from niven.engine.canonical import seal
    from niven.engine.exposure import detection_horizon
    from niven.engine.operator import evaluate as evaluate_operator
    from niven.engine.site_concession import evaluate as evaluate_site_concession
    from niven.engine.utility import evaluate as evaluate_utility
    from niven.engine.zone_repetition import evaluate as evaluate_zone_repetition
    from niven.engine.zone_repetition import longest_run

    expectations: list[Expectation] = []

    def expect(card: str, field: str, label: str, fragment: str) -> None:
        expectations.append((card, field, label, fragment))

    site = evaluate_site_concession(con, "Cloud9", "lotus")
    expect("seal", "digest", "Cloud9 Lotus site-concession seal", seal(site)["sha256"])
    mid_site = site["zones"]["mid"]
    site_mid_early = [str(mid_site["n_early"]), str(mid_site["n_rounds"])]
    other_zones = [finding for zone, finding in site["zones"].items() if zone != "mid"]
    site_mid_rest = [
        str(sum(finding["n_early"] for finding in other_zones)),
        str(sum(finding["n_rounds"] for finding in other_zones)),
    ]
    expect("site", "mid-count", "Cloud9 mid early-concession count", fraction_text(site_mid_early))
    expect("site", "mid-rate", "Cloud9 mid early-concession rate", "MID (early) " + percent_text(site_mid_early))
    expect("site", "rest-rate", "Cloud9 rest-of-map early-concession rate", "REST OF MAP " + percent_text(site_mid_rest))
    expect("site", "mid-p", "Cloud9 mid exact p-value display", approx_p_text(mid_site["fisher_p_value"]))
    corrected_alpha = site["bonferroni_alpha"]
    alpha_decimal = (
        Decimal(int(corrected_alpha[0])) / Decimal(int(corrected_alpha[1]))
    ).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
    expect("site", "alpha", "Cloud9 corrected alpha display", f"{alpha_decimal:.4f}")
    lotus_series_count = con.execute(
        "SELECT count(DISTINCT series_id) FROM games WHERE lower(map_name) = ?",
        ["lotus"],
    ).fetchone()[0]
    expect("series", "count", "Lotus series count", f"all {lotus_series_count} Lotus series")

    utility = evaluate_utility(
        con, "Leviatan", "defender", "lotus", ability="dark-cover"
    )
    north = utility["zones"]["north"]
    south = utility["zones"]["south"]
    mid = utility["zones"]["mid"]
    focus_cast_total = sum(finding["focus_casts"] for finding in utility["zones"].values())
    field_cast_total = sum(finding["field_casts"] for finding in utility["zones"].values())
    expect("utility-north", "own-casts", "Leviatan north own casts", fraction_text([north["focus_casts"], focus_cast_total]) + " own casts in zone")
    expect("utility-north", "field-casts", "Leviatan north field casts", fraction_text([north["field_casts"], field_cast_total]) + " field casts in zone")
    expect("utility-north", "own-rate", "Leviatan north own rate", "LEVIATÁN " + percent_text(north["focus_rate"]))
    expect("utility-north", "field-rate", "Leviatan north field rate", "FIELD " + percent_text(north["field_rate"]))
    expect("utility-north", "exact-p", "Leviatan north exact p-value", fraction_text(north["p_value"]))
    expect("utility-north", "alpha", "Leviatan corrected alpha", fraction_text(utility["bonferroni_alpha"]))
    expect("utility-north", "zone-count", "Leviatan tested-zone count", f'{utility["n_zones_tested"]} zones tested')
    expect("utility-south", "own-casts", "Leviatan south own casts", fraction_text([south["focus_casts"], focus_cast_total]) + " own casts in zone")
    expect("utility-south", "field-casts", "Leviatan south field casts", fraction_text([south["field_casts"], field_cast_total]) + " field casts in zone")
    expect("utility-south", "own-rate", "Leviatan south own rate", "LEVIATÁN " + percent_text(south["focus_rate"]))
    expect("utility-south", "field-rate", "Leviatan south field rate", "FIELD " + percent_text(south["field_rate"]))
    expect(
        "utility-mid", "comparison", "Leviatan mid-zone comparison",
        f'Mid zone: {mid["focus_casts"]}/{focus_cast_total} '
        f'vs field {mid["field_casts"]}/{field_cast_total}',
    )

    horizon = detection_horizon(con, "Cloud9", "lotus")
    expect(
        "horizon", "site", "Cloud9 site-concession detection horizon",
        f'{horizon["site_concession"]["games_needed"]} of Cloud9\'s '
        f'{horizon["n_games_total"]} Lotus maps',
    )
    utility_horizons = [
        result["games_needed"] for result in horizon["utility"].values()
    ]
    if any(value is None for value in utility_horizons):
        utility_display = "no utility horizon"
    elif len(set(utility_horizons)) == 1:
        count = utility_horizons[0]
        utility_display = f"{count} map" if count == 1 else f"{count} maps"
    else:
        utility_display = f"{min(utility_horizons)}–{max(utility_horizons)} maps"
    expect("horizon", "utility", "Cloud9 utility detection horizon range", utility_display)

    repetition = evaluate_zone_repetition(con, "Leviatan", "lotus")
    series_game_ids = {
        row[0]
        for row in con.execute(
            "SELECT game_id FROM games WHERE series_id = ? AND lower(map_name) = ?",
            [RETRACTED_SERIES_ID, "lotus"],
        ).fetchall()
    }
    retracted_game = next(
        (
            game
            for game_id, game in repetition["games"].items()
            if game_id in series_game_ids
            and game.get("verdict") == "ABSTAIN"
            and "p_value" in game
            and game.get("sequence") == list(RETRACTED_SEQUENCE)
        ),
        None,
    )
    if retracted_game is None:
        raise ValueError(f"no tested Leviatan Lotus game found in series {RETRACTED_SERIES_ID}")
    expect("repetition", "series", "Retracted Leviatan series", f"series {RETRACTED_SERIES_ID}")
    expect("repetition", "sequence", "Retracted Leviatan zone sequence", _sequence_fragment(retracted_game["sequence"]))
    _, streak_length = longest_run(tuple(retracted_game["sequence"]))
    expect("repetition", "streak", "Retracted Leviatan longest streak", f"{streak_length}-long streak")
    expect("repetition", "exact-p", "Retracted Leviatan exact p-value", fraction_text(retracted_game["p_value"]))
    expect("repetition", "alpha", "Zone-repetition corrected alpha", fraction_text(repetition["bonferroni_alpha"]))
    expect("repetition", "test-count", "Zone-repetition real-test count", f'{repetition["n_real_tests"]} games tested')

    for team_name, page_label, card in (
        ("Cloud9", "Cloud9", "operator-cloud9"),
        ("Cloud9 GC", "Cloud9 GC", "operator-cloud9-gc"),
        ("Leviatan", "Leviatán", "operator-leviatan"),
    ):
        expect(card, "team", f"{page_label} team label", page_label)
        operator = evaluate_operator(con, team_name, "lotus")
        expect(
            card, "rounds", f"{page_label} Operator rounds",
            fraction_text([operator["n_operator_rounds"], operator["total_rounds"]]),
        )
        expect(
            card, "buys", f"{page_label} off-economy Operator buys",
            f'{len(operator["off_economy_buys"])} off-economy buys',
        )

    return expectations


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, default=niven_db_path())
    parser.add_argument("--page", type=Path, default=DEFAULT_PAGE)
    args = parser.parse_args(argv)

    html = args.page.read_text(encoding="utf-8")
    con = duckdb.connect(str(args.database), read_only=True)
    try:
        expectations = demo_expectations(con)
    finally:
        con.close()

    print(f"Database: {args.database} (read-only)")
    print(f"Page: {args.page}")
    results = check_page(html, expectations)
    for label, fragment, found in results:
        print(f"{'PASS' if found else 'FAIL'}: {label}")
        if not found:
            missing = fragment if len(fragment) <= 160 else f"{fragment[:157]}..."
            print(f"  Expected fragment: {missing}")
    print("NOTE: the historical narrator exhibit is intentionally excluded.")
    return 0 if all(found for _, _, found in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
