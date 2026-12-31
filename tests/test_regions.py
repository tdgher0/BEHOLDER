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


def test_india_search_requires_evidence(monkeypatch):
    from exhibition import india
    claims = {("work", "P170"): "artist", ("artist", "P19"): "city"}
    monkeypatch.setattr(india, "one", lambda q, p: claims.get((q, p), ""))
    monkeypatch.setattr(india, "values", lambda q, p: ["Q668"] if p == "P27" else [claims.get((q, p))])
    assert not india.connected("work")
    claims["city", "P17"] = "Q668"
    assert india.connected("work")
    claims.clear()
    claims["work", "P1071"] = "Q668"
    assert india.connected("work")


def test_indian_series_caption():
    from exhibition.india import caption
    title = "Krishna in the garden, from a manuscript of the Bhagavata Purana"
    assert caption(dict(title=title, culture=["India"])) == "Krishna in the garden"
    assert caption(dict(title=title, culture=["France"])) == title


def test_country_matches_must_agree(monkeypatch):
    from exhibition import worldwide as w
    claims = {"P27": ["Q155"], "P17": ["Q17"]}
    monkeypatch.setattr(w, "values", lambda q, p: claims.get(p, []))
    monkeypatch.setattr(w, "one", lambda q, p: claims.get(p, [""])[0])
    assert not w.matches("work", "South America")
    claims["P17"] = ["Q155"]
    assert w.matches("work", "South America")
    claims["P495"] = ["Q17"]
    assert w.matches("work", "Asia")
    claims["P1071"] = ["Q258"]
    assert w.matches("work", "Africa")
