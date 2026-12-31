import re
from .india import PARTNERS
from .africa import SOURCES
from .worldwide import matches, SEARCHES
from .holdings import MUSEUMS
from .linked_data import ENTITIES, label, one, values, year


def painting(q):
    affiliations = set(values(q, "P195")) & MUSEUMS.keys()
    if not affiliations and any(matches(q, region) for region in SEARCHES):
        affiliations = set(values(q, "P195")) & (PARTNERS.keys() | SOURCES.keys())
        owner = one(q, "P195")
        if label(owner) and {"Q33506", "Q207694"}.intersection(values(owner, "P31")):
            affiliations.add(owner)
    if len(affiliations) != 1:
        return
    museum, artist = affiliations.pop(), one(q, "P170")
    if "Q3305213" not in values(q, "P31"):
        return
    if one(artist, "P31") != "Q5" or not 1 < len(label(artist)) <= 32:
        return
    title = label(q) or ENTITIES[q]["labels"].get("pt", {}).get("value", "")
    if not re.fullmatch(r"[\w .,’'&():–—-]{3,44}", title):
        return
    if re.search(r"still[ -]life|nature morte|untitled|fragment|study of|verso|natura morta", title, re.I):
        return
    date, died = year(q, "P571"), year(artist, "P570")
    if not (0 < date <= min(1929, died) and died <= 1955 and date >= year(artist, "P569")):
        return
    claims = ENTITIES[q]["claims"]
    if any("P582" in s.get("qualifiers", {}) for s in claims["P195"]):
        return
    if any(s.get("qualifiers") for s in claims["P170"]):
        return
    if any(s["mainsnak"].get("datavalue", {}).get("value", {}).get("precision", 0) < 9
           for s in claims["P571"] if s["rank"] != "deprecated"):
        return
    file = one(q, "P18")
    if not file.lower().endswith((".jpg", ".jpeg")) or "|" in file or len(file) > 180:
        return
    genre = label(one(q, "P136"))
    if "still life" in genre.lower():
        return
    return dict(title=title, artist=label(artist), date=str(date), medium="Painting",
                museum=MUSEUMS.get(museum) or PARTNERS.get(museum) or label(museum) or SOURCES[museum], file=file)
