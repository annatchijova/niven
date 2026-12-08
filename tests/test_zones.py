from niven.engine.zones import lotus_zone


def test_three_observed_clusters_classify_correctly():
    assert lotus_zone(-5455.33) == "south"
    assert lotus_zone(-4067.05) == "south"
    assert lotus_zone(-473.81) == "mid"
    assert lotus_zone(1231.91) == "mid"
    assert lotus_zone(4748.48) == "north"
    assert lotus_zone(6513.54) == "north"
