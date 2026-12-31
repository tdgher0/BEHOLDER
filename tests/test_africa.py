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


def test_archive_requires_artist_and_exact_file(monkeypatch):
    from exhibition import artist_search as search
    item = search.ARCHIVE[0]
    country = search.COUNTRY_IDS[item["country"]]
    facts = dict(P31="Q5", P19="city", P27=country, P17=country)
    monkeypatch.setattr(search, "fetch", lambda ids: None)
    monkeypatch.setattr(search, "label", lambda q: item["artist"])
    monkeypatch.setattr(search, "one", lambda q, p: facts[p])
    monkeypatch.setattr(search, "values", lambda q, p: [facts[p]])
    monkeypatch.setattr(search, "year", lambda q, p: item["died"] if p == "P570" else 1770)
    info = dict(sha1=item["revision"], extmetadata={})
    assert search.check_archive(item, info)
    assert not search.check_archive(dict(item, artist="Unknown"), info)
    assert not search.check_archive(item, dict(info, sha1="changed"))
    restricted = {"Restrictions": {"value": "restricted"}}
    assert not search.check_archive(item, dict(info, extmetadata=restricted))
    facts["P27"] = "other"
    assert not search.check_archive(item, info)
