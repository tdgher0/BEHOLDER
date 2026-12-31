import json
from pathlib import Path
from .linked_data import fetch, one, values

CITIES = json.loads(Path(__file__).with_name("african_places.json").read_text())
HISTORIC = {"Q370736", "Q218272", "Q127861", "Q124943", "Q550374", "Q193619"}
SOURCES = {
    "Q1908321": "Mathaf, Doha", "Q6033943": "Museum of Fine Arts of Cordoba",
    "Q23402": "Musee d'Orsay", "Q1465805": "Clark Art Institute",
    "Q1192305": "Smithsonian American Art Museum", "Q671384": "National Gallery of Denmark",
    "Q3329619": "Museum of Art and History, Narbonne", "Q3192181": "Matisse Museum",
}
SUBJECTS = "African subjects"


def prepare_context(ids):
    fetch({v for q in ids for v in list(values(q, "P180"))[:3]})
    artists = {one(q, "P170") for q in ids}
    fetch({one(a, p) for a in artists for p in ("P19", "P20")}, labels=True)


def subject_match(q):
    people = list(values(q, "P180"))[:3]
    if any(p in CITIES for p in people):
        return True
    return one(q, "P136") == "Q134307" and any(
        one(p, "P31") == "Q5" and one(p, "P19") in CITIES for p in people)


def local_match(q):
    artist = one(q, "P170")
    if one(q, "P1071") in CITIES or one(q, "P495") in HISTORIC:
        return True
    if one(artist, "P19") not in CITIES:
        return False
    return bool(HISTORIC.intersection(values(artist, "P27"))
                or CITIES.keys() & set(values(artist, "P937")))
