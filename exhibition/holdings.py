from urllib.parse import urlencode
from .source import get
from .india import WORLD, QUERY
from .regions import PRIORITY, rotation
from .collections_api import RECORDS
from .linked_data import fetch, one, values

MUSEUMS = {r["collection_id"]: r["museum"] for r in RECORDS}
MUSEUMS.update(Q160236="Metropolitan Museum of Art", Q190804="Rijksmuseum",
               Q214867="National Gallery of Art, Washington")
MUSEUMS.update(PRIORITY)
MUSEUMS[WORLD] = "India worldwide"
BATCH = 24
ENDPOINT = "https://query.wikidata.org/sparql?"


def discover(museum, offset):
    if museum not in MUSEUMS:
        raise ValueError(museum)
    query = f"""SELECT DISTINCT ?w WHERE {{
        ?w wdt:P195 wd:{museum}; wdt:P31 wd:Q3305213; wdt:P18 ?i;
           wdt:P170 ?a; wdt:P571 ?d. ?a wdt:P570 ?death .
        FILTER(YEAR(?death)<1956 && YEAR(?d)<1930)
    }} ORDER BY ?w LIMIT {BATCH} OFFSET {int(offset)}"""
    if museum == WORLD:
        query = f"{QUERY} LIMIT {BATCH} OFFSET {int(offset)}"
    result = get(ENDPOINT + urlencode(dict(format="json", query=query)))
    return [r["w"]["value"].split("/")[-1] for r in result["results"]["bindings"]]


def prepare(ids):
    fetch(ids)
    artists = {one(q, "P170") for q in ids}
    fetch(artists)
    fetch({one(a, p) for a in artists if "Q668" in values(a, "P27")
           for p in ("P19", "P20")} | {one(a, p) for q in ids if one(q, "P1071") == "Q668"
                                      for a in [one(q, "P170")] for p in ("P19", "P20")})
    related = ("P180", "P144", "P88", "P608", "P135", "P1071", "P136")
    links = ("P1066", "P802", "P737", "P937", "P800", "P69")
    subjects = [list(values(q, "P180"))[:3] for q in ids]
    people = {v for group in subjects if len(group) > 1 for v in group}
    fetch(people)
    refs = {v for q in ids for p in related for v in list(values(q, p))[:5]}
    refs.update(v for a in artists for p in links for v in list(values(a, p))[:4])
    refs.update(v for a in artists for p in ["P69", "P937"] for v in list(values(a, p))[:100])
    fetch(refs, labels=True)
