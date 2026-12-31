import json
from .regional_query import page
from .artist_search import ARTISTS, artist_matches
from .africa import SUBJECTS, local_match, subject_match
from .african_search import discover_africa
from pathlib import Path
from .india import WORLD, connected, indian_record
from .linked_data import one, values

COUNTRIES = json.loads(Path(__file__).with_name("countries.json").read_text(encoding="utf8"))
SEARCHES = {name: set(items) - {"Q668"} for name, items in COUNTRIES.items()}
SEARCHES[ARTISTS] = SEARCHES["Africa"]
SEARCHES["African places"] = set()
SEARCHES[SUBJECTS] = set()
SEARCHES[WORLD] = {"Q668"}
ALL = set.union(*SEARCHES.values())
NAMES = {n for group in COUNTRIES.values() for n in group.values()} | {"China", "Korea"}


def matches(q, region):
    if region == ARTISTS:
        return artist_matches(one(q, "P170"), SEARCHES["Africa"])
    if region == SUBJECTS:
        return subject_match(q)
    if region == "African places":
        return local_match(q)
    if region == WORLD:
        return connected(q)
    countries = SEARCHES[region]
    if any(one(q, p) in countries for p in ("P495", "P1071")):
        return True
    artist = one(q, "P170")
    birth = one(artist, "P19")
    return bool(countries.intersection(values(artist, "P27")).intersection(values(birth, "P17")))


def priority(record):
    return indian_record(record) or any(
        part.strip() in NAMES for c in record.get("culture") or [] for part in c.split(","))


def regional_page(endpoint, region, offset, size):
    if region in (SUBJECTS, "African places"):
        start, index = divmod(offset, 12 * size)
        works = discover_africa(endpoint, region, start * 12 * size, 12 * size)
        return works[index:index + size]
    ids = tuple(sorted(SEARCHES[region]))
    return page(endpoint, ids, offset, size, region == ARTISTS)
