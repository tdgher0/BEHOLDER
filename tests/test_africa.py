from exhibition import africa


def test_birthplace_alone_is_not_origin(monkeypatch):
    facts = {"P19": "Q85"}
    monkeypatch.setattr(africa, "one", lambda q, p: facts.get(p, ""))
    monkeypatch.setattr(africa, "values", lambda q, p: [facts.get(p, "")])
    assert not africa.local_match("painting")
    facts["P937"] = "Q87"
    assert africa.local_match("painting")
    facts.clear()
    facts["P1071"] = "Q5465"
    assert africa.local_match("painting")


def test_subject_is_not_origin(monkeypatch):
    facts = {"P180": "Q85"}
    monkeypatch.setattr(africa, "one", lambda q, p: facts.get(p, ""))
    monkeypatch.setattr(africa, "values", lambda q, p: [facts.get(p, "")])
    assert africa.subject_match("painting")
    assert not africa.local_match("painting")
    facts.update(P180="person", P31="Q5", P19="Q87")
    assert not africa.subject_match("painting")
    facts["P136"] = "Q134307"
    assert africa.subject_match("painting")
