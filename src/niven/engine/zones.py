"""Zone classification for Lotus plant positions.

Lotus has three sites, and the plant-position data confirms it: binning 595
real plant `y` coordinates (every Lotus round in the level-1 dataset with a
plant) shows three tight clusters separated by two gaps over 3500 units wide
-- nowhere near the noise level of within-cluster spread. See the session
notes; reproduced here as the two boundaries, placed at each gap's midpoint:

    cluster 1 (south): y in [-5455.33, -4067.05]
    gap:                    -4067.05 .. -473.81   (width 3593.24)
    cluster 2 (mid):   y in [ -473.81,  1231.91]
    gap:                      1231.91 .. 4748.48   (width 3516.57)
    cluster 3 (north): y in [ 4748.48,  6513.54]

No site is named "A", "B", or "C": that mapping needs calibration against
the map image, which is exactly the step that produced calibration bugs in
two prior hackathon entries (Spector, C9 StratOS). These are observed,
reproducible clusters, not asserted site identities -- if Lotus's map pool
or this dataset's coverage changes, re-derive the boundaries rather than
trust these constants blindly.
"""

from __future__ import annotations

_SOUTH_MID_BOUNDARY = (-4067.0498 + -473.807068) / 2  # -2270.428434
_MID_NORTH_BOUNDARY = (1231.91431 + 4748.48389) / 2  # 2990.19910


def lotus_zone(plant_y: float) -> str:
    """Classify a Lotus plant's y-coordinate into one of three observed zones."""
    if plant_y < _SOUTH_MID_BOUNDARY:
        return "south"
    if plant_y < _MID_NORTH_BOUNDARY:
        return "mid"
    return "north"
