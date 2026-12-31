import re
from .linked_data import one, values

WORLD = "india-world"
PARTNERS = {
    "Q657415": "Cleveland Museum of Art", "Q3783572": "Harvard Art Museums",
    "Q809600": "Fogg Museum", "Q2493390": "Arthur M. Sackler Museum",
    "Q1368166": "San Diego Museum of Art", "Q1075126": "Freer Gallery of Art",
    "Q636400": "Ashmolean Museum", "Q213322": "Victoria and Albert Museum",
    "Q1640876": "Lahore Museum", "Q2970522": "Cincinnati Art Museum",
    "Q430682": "Tate", "Q180788": "National Gallery, London",
    "Q7981191": "Wellcome Collection", "Q764804": "Kenwood House",
}
QUERY = """SELECT DISTINCT ?w WHERE {
    { ?w wdt:P495 wd:Q668 } UNION { ?a wdt:P27 wd:Q668 . ?w wdt:P170 ?a }
    UNION { ?w wdt:P1071 wd:Q668 }
    ?w wdt:P195 ?m; wdt:P31 wd:Q3305213; wdt:P18 ?i;
       wdt:P170 ?a; wdt:P571 ?d. ?a wdt:P570 ?death .
    FILTER(YEAR(?death)<1956 && YEAR(?d)<1930)
} ORDER BY ?w"""


def connected(q):
    artist = one(q, "P170")
    return (one(q, "P495") == "Q668" or one(q, "P1071") == "Q668"
            or ("Q668" in values(artist, "P27")
                and "Q668" in values(one(artist, "P19"), "P17")))


def indian_record(x):
    return any(re.search(r"\bIndia\b", c) for c in x.get("culture") or [])


def caption(x):
    from .select_art import clean
    title = clean(x["title"])
    from .worldwide import priority
    if len(x["title"]) <= 55 or not priority(x):
        return title
    return re.split(r", (?:folio |page |painting \d+ )?from (?:a |an |the )?", title, 1)[0]
