"""Zone classification for plant positions, per map.

Each map's sites are observed, reproducible clusters in plant-position
data -- never named "A", "B", or "C". That mapping needs calibration
against the map image, which is exactly the step that produced
calibration bugs in two prior hackathon entries (Spector, C9 StratOS).

The separating *axis* is not the same across maps, and was not assumed to
be: Lotus's three sites separate cleanly along `y` (x is narrow, ~3260
units; y spans ~12000, with two gaps over 3500 units wide). Haven's
separate along `x` instead (y is narrow, ~1650 units; x spans ~10400,
with two gaps over 3000 units wide) -- checked against real plant data
for both maps before writing either map's boundaries, not inferred from
one map to the other.

Every engine pools rounds across ~14-15 patches per map (too fragmented,
1-12 games each, to re-test per patch with any power). Checked rather
than assumed: Lotus's plant-position range is identical between the
earliest and latest patches in this dataset, so these boundaries are not
an artifact of pooling across a map geometry that changed -- see
`docs/investigacion/dominio-hackathon-y-perfilamiento.md` §9.2 for the
numbers and for what this check does *not* cover (tactical meta drift).

    Lotus (axis y, from 595 real plants):
        cluster "south": y in [-5455.33, -4067.05]
        gap:                   -4067.05 .. -473.81   (width 3593.24)
        cluster "mid":   y in [ -473.81,  1231.91]
        gap:                     1231.91 .. 4748.48   (width 3516.57)
        cluster "north": y in [ 4748.48,  6513.54]

    Haven (axis x, from 477 real plants):
        cluster "west":  x in [-3057.47, -1717.58]
        gap:                   -1717.58 .. 1312.15   (width 3029.73)
        cluster "mid":   x in [ 1312.15,  2580.42]
        gap:                     2580.42 .. 5917.37   (width 3336.95)
        cluster "east":  x in [ 5917.37,  7356.29]

Adding a map means deriving its own boundaries the same way (plot plant
positions, find the axis with the wide range, find its largest gaps) --
never copying another map's constants, since there's no reason to expect
the same axis or the same boundary values to hold.
"""

from __future__ import annotations

# axis -> which coordinate to read; boundaries -> ascending midpoints between
# clusters, each gap's midpoint computed once here from the two real cluster
# edges either side of it (see the derivations in the docstring above).
_LOTUS_SOUTH_MID = (-4067.0498 + -473.807068) / 2  # -2270.428434
_LOTUS_MID_NORTH = (1231.91431 + 4748.48389) / 2  # 2990.199100

_HAVEN_WEST_MID = (-1717.57861 + 1312.1488) / 2  # -202.714905
_HAVEN_MID_EAST = (2580.42456 + 5917.37109) / 2  # 4248.897825

_MAP_ZONES: dict[str, tuple[str, tuple[float, float], tuple[str, str, str]]] = {
    # axis, (first_boundary, second_boundary), (zone_below_first, zone_between, zone_above_second)
    "lotus": ("y", (_LOTUS_SOUTH_MID, _LOTUS_MID_NORTH), ("south", "mid", "north")),
    "haven": ("x", (_HAVEN_WEST_MID, _HAVEN_MID_EAST), ("west", "mid", "east")),
}


def supported_maps() -> list[str]:
    return sorted(_MAP_ZONES)


def zone_for(map_name: str, x: float, y: float) -> str:
    """Classify a plant position into one of the map's observed zones.

    Raises `KeyError` for a map with no derived boundaries yet -- never
    silently falls back to another map's axis or constants.
    """
    axis, (lower, upper), (zone_a, zone_b, zone_c) = _MAP_ZONES[map_name]
    value = x if axis == "x" else y
    if value < lower:
        return zone_a
    if value < upper:
        return zone_b
    return zone_c


def lotus_zone(y: float) -> str:
    """Backward-compatible alias for `zone_for("lotus", x=0, y)` -- `x` is unused for Lotus."""
    return zone_for("lotus", 0.0, y)
