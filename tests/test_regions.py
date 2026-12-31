from exhibition.holdings import MUSEUMS
from exhibition.regions import INDIA, ASIA, AFRICA, SOUTH_AMERICA, PRIORITY, rotation


def test_rotation():
    order = rotation(MUSEUMS, 0)
    assert len(order) == len(set(order)) == len(MUSEUMS)
    assert set(order) == set(MUSEUMS)
    assert len(PRIORITY) == 26
    assert set(order[:26]) == set(PRIORITY)
    for pos, region in enumerate((INDIA, AFRICA, ASIA, SOUTH_AMERICA)):
        assert order[pos] in region
        assert rotation(MUSEUMS, 1)[pos] != order[pos]
