"""Zone classification for plant positions, per map.

Each map's sites are observed, reproducible clusters in plant-position
data -- never named "A", "B", or "C". That mapping needs calibration
against the map image, which is exactly the step that produced
calibration bugs in two prior hackathon entries (Spector, C9 StratOS).

Neither the separating *axis* nor the *number of clusters* is assumed to
transfer between maps -- both are found by checking, per map:

- Lotus's three sites separate cleanly along `y` (x is narrow, ~3260
  units; y spans ~12000, with two gaps over 3500 units wide).
- Haven's three separate along `x` instead (y is narrow, ~1650 units; x
  spans ~10400, with two gaps over 3000 units wide).
- Split has only *two* clusters, not three: one dominant gap on `x`
  (7862.7 units) nearly 18x the next-largest gap (428.2, well within
  normal within-cluster noise).
- Ascent likewise has two, also on `x`: one gap of 7502.3 units, 27.3x
  the next-largest (274.9). That split is present in all 8 patches and
  all 8 team pairings in this dataset, so it is not an artifact of one
  patch's geometry or one matchup's habits.
- Bind, Pearl, and Icebox each have two as well, and each was checked the
  same way: a single dominant gap (5854.2, 7313.7, 6894.1 units), 10.5x
  to 13.8x the next-largest on that map, with plants on both sides of it
  in every patch and every team pairing. Those ratios are smaller than
  Split's 18x or Ascent's 27x but still an order of magnitude above
  within-cluster spacing. Bind and Pearl separate on `y` (their `x` spans
  only ~2100 and ~2800 units); Icebox separates on `x` (its `y` spans
  ~3150).
- Fracture, Sunset, Corrode, Abyss, and Summit are two-cluster maps too,
  at 14.4x to 20.4x, again with both sides represented in every patch and
  every pairing. Three of them rest on a thinner sample than the rest of
  this table -- 59, 52, and 48 plants for Corrode, Abyss, and Summit --
  which is enough to locate a gap that wide but not enough to say anything
  about structure *within* either cluster. Fracture, Sunset, and Summit
  separate on `y`; Corrode and Abyss on `x`.
- Breeze stays out: 24 plants is too few to derive a boundary from, so
  `zone_for` raises for it rather than guessing one. Being absent from
  this table is the honest state, not an omission to be filled in.

The zone schema below supports any number of clusters per map for exactly
this reason, rather than assuming every map has three sites the way the
first two did.

Every engine pools rounds across 8-15 distinct patches per map in this
dataset (1-12 games per patch). Comparing patches 10.x with 13.x, the
outer coordinate ranges overlap on each map's configured axis. This does
not re-check every internal zone boundary or tactical-meta drift -- see
`docs/investigacion/dominio-hackathon-y-perfilamiento.md` §9.2 for the
method, results, and limits.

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

    Split (axis x, from 171 real plants):
        cluster "west":  x in [-2498.36,  -842.03]
        gap:                    -842.03 .. 7020.71   (width 7862.74)
        cluster "east":  x in [ 7020.71,  8257.996]

    Ascent (axis x, from 141 real plants):
        cluster "west":  x in [-3986.95, -2342.02]
        gap:                   -2342.02 .. 5160.30   (width 7502.32)
        cluster "east":  x in [ 5160.30,  6858.00]

    Bind (axis y, from 136 real plants):
        cluster "south": y in [-5428.39, -4152.32]
        gap:                   -4152.32 .. 1701.91   (width 5854.23)
        cluster "north": y in [ 1701.91,  3259.89]

    Pearl (axis y, from 162 real plants):
        cluster "south": y in [-4397.88, -3228.14]
        gap:                   -3228.14 .. 4085.58   (width 7313.72)
        cluster "north": y in [ 4085.58,  5618.16]

    Icebox (axis x, from 109 real plants):
        cluster "west":  x in [-8245.56, -6490.26]
        gap:                   -6490.26 ..  403.87   (width 6894.13)
        cluster "east":  x in [  403.87,  1925.33]

    Fracture (axis y, from 111 real plants):
        cluster "south": y in [-6601.99, -5007.48]
        gap:                   -5007.48 .. 3529.40   (width 8536.89)
        cluster "north": y in [ 3529.40,  4652.03]

    Sunset (axis y, from 88 real plants):
        cluster "south": y in [-5193.83, -3834.93]
        gap:                   -3834.93 .. 3407.15   (width 7242.08)
        cluster "north": y in [ 3407.15,  4774.88]

    Corrode (axis x, from 59 real plants):
        cluster "west":  x in [-4332.93, -3357.64]
        gap:                   -3357.64 .. 3712.17   (width 7069.81)
        cluster "east":  x in [ 3712.17,  5057.98]

    Abyss (axis x, from 52 real plants):
        cluster "west":  x in [-5933.00, -4040.49]
        gap:                   -4040.49 .. 4249.02   (width 8289.51)
        cluster "east":  x in [ 4249.02,  4945.61]

    Summit (axis y, from 48 real plants):
        cluster "south": y in [  142.01,  1658.00]
        gap:                    1658.00 .. 10907.05  (width 9249.05)
        cluster "north": y in [10907.05, 12157.99]

Adding a map means deriving its own boundaries the same way (plot plant
positions, find the axis with the wide range, find its largest gaps, and
check how many of those gaps are actually large relative to the rest --
never assume three) -- never copying another map's constants or cluster
count.
"""

from __future__ import annotations

# axis -> which coordinate to read; boundaries -> ascending midpoints between
# clusters (each computed once here from the two real cluster edges either
# side of it -- see the derivations in the docstring above); zones -> names,
# always one more entry than boundaries.
_LOTUS_SOUTH_MID = (-4067.0498 + -473.807068) / 2  # -2270.428434
_LOTUS_MID_NORTH = (1231.91431 + 4748.48389) / 2  # 2990.199100

_HAVEN_WEST_MID = (-1717.57861 + 1312.1488) / 2  # -202.714905
_HAVEN_MID_EAST = (2580.42456 + 5917.37109) / 2  # 4248.897825

_SPLIT_WEST_EAST = (-842.0271 + 7020.71191) / 2  # 3089.342405

_ASCENT_WEST_EAST = (-2342.02026 + 5160.29639) / 2  # 1409.138065

_BIND_SOUTH_NORTH = (-4152.31836 + 1701.91467) / 2  # -1225.201845
_PEARL_SOUTH_NORTH = (-3228.13965 + 4085.57886) / 2  # 428.719605
_ICEBOX_WEST_EAST = (-6490.26416 + 403.870514) / 2  # -3043.196823

_FRACTURE_SOUTH_NORTH = (-5007.48389 + 3529.40356) / 2  # -739.040165
_SUNSET_SOUTH_NORTH = (-3834.93188 + 3407.14917) / 2  # -213.891355
_CORRODE_WEST_EAST = (-3357.64 + 3712.17017) / 2  # 177.265085
_ABYSS_WEST_EAST = (-4040.49194 + 4249.01953) / 2  # 104.263795
_SUMMIT_SOUTH_NORTH = (1657.99854 + 10907.0498) / 2  # 6282.524170

_MAP_ZONES: dict[str, tuple[str, list[float], list[str]]] = {
    # axis, [ascending boundaries], [zone names, len(boundaries) + 1]
    "lotus": ("y", [_LOTUS_SOUTH_MID, _LOTUS_MID_NORTH], ["south", "mid", "north"]),
    "haven": ("x", [_HAVEN_WEST_MID, _HAVEN_MID_EAST], ["west", "mid", "east"]),
    "split": ("x", [_SPLIT_WEST_EAST], ["west", "east"]),
    "ascent": ("x", [_ASCENT_WEST_EAST], ["west", "east"]),
    "bind": ("y", [_BIND_SOUTH_NORTH], ["south", "north"]),
    "pearl": ("y", [_PEARL_SOUTH_NORTH], ["south", "north"]),
    "icebox": ("x", [_ICEBOX_WEST_EAST], ["west", "east"]),
    "fracture": ("y", [_FRACTURE_SOUTH_NORTH], ["south", "north"]),
    "sunset": ("y", [_SUNSET_SOUTH_NORTH], ["south", "north"]),
    "corrode": ("x", [_CORRODE_WEST_EAST], ["west", "east"]),
    "abyss": ("x", [_ABYSS_WEST_EAST], ["west", "east"]),
    "summit": ("y", [_SUMMIT_SOUTH_NORTH], ["south", "north"]),
}


def supported_maps() -> list[str]:
    return sorted(_MAP_ZONES)


def map_axis(map_name: str) -> str:
    """Return the coordinate a map's zones separate on, as derived above.

    Raises `KeyError` for a map with no derived boundaries yet, so a caller
    reading plant geometry cannot quietly pick the wrong coordinate.
    """
    return _MAP_ZONES[map_name][0]


def zone_for(map_name: str, x: float, y: float) -> str:
    """Classify a plant position into one of the map's observed zones.

    Raises `KeyError` for a map with no derived boundaries yet -- never
    silently falls back to another map's axis, boundaries, or zone count.
    """
    axis, boundaries, zone_names = _MAP_ZONES[map_name]
    value = x if axis == "x" else y
    for boundary, zone_name in zip(boundaries, zone_names):
        if value < boundary:
            return zone_name
    return zone_names[-1]


def lotus_zone(y: float) -> str:
    """Backward-compatible alias for `zone_for("lotus", x=0, y)` -- `x` is unused for Lotus."""
    return zone_for("lotus", 0.0, y)
