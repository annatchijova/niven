from niven.engine.zones import lotus_zone, map_axis, supported_maps, zone_for


def test_three_observed_clusters_classify_correctly():
    assert lotus_zone(-5455.33) == "south"
    assert lotus_zone(-4067.05) == "south"
    assert lotus_zone(-473.81) == "mid"
    assert lotus_zone(1231.91) == "mid"
    assert lotus_zone(4748.48) == "north"
    assert lotus_zone(6513.54) == "north"


def test_haven_separates_on_x_not_y():
    # x is the varying axis for Haven -- y is passed but must be ignored.
    assert zone_for("haven", x=-3057.47, y=0.0) == "west"
    assert zone_for("haven", x=-1717.58, y=99999.0) == "west"
    assert zone_for("haven", x=1312.15, y=-99999.0) == "mid"
    assert zone_for("haven", x=2580.42, y=0.0) == "mid"
    assert zone_for("haven", x=5917.37, y=0.0) == "east"
    assert zone_for("haven", x=7356.29, y=0.0) == "east"


def test_lotus_separates_on_y_not_x():
    assert zone_for("lotus", x=99999.0, y=-5455.33) == "south"
    assert zone_for("lotus", x=-99999.0, y=6513.54) == "north"


def test_split_has_only_two_clusters_not_three():
    assert zone_for("split", x=-2498.36, y=0.0) == "west"
    assert zone_for("split", x=-842.03, y=0.0) == "west"
    assert zone_for("split", x=7020.71, y=0.0) == "east"
    assert zone_for("split", x=8257.996, y=0.0) == "east"


def test_ascent_has_two_clusters_on_x_like_split_not_three():
    assert zone_for("ascent", x=-3986.95, y=0.0) == "west"
    assert zone_for("ascent", x=-2342.02, y=99999.0) == "west"
    assert zone_for("ascent", x=5160.30, y=-99999.0) == "east"
    assert zone_for("ascent", x=6858.00, y=0.0) == "east"


def test_unknown_map_raises_rather_than_guessing():
    import pytest

    # Bind has rounds in this dataset but no derived boundaries yet.
    with pytest.raises(KeyError):
        zone_for("bind", x=0.0, y=0.0)

    with pytest.raises(KeyError):
        map_axis("bind")


def test_supported_maps_lists_every_map_with_derived_boundaries():
    assert supported_maps() == ["ascent", "haven", "lotus", "split"]
