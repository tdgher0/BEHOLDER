from functools import lru_cache
from urllib.parse import urlencode
from .source import get
from .artist_search import creator_query


@lru_cache(maxsize=8)
def batch(endpoint, countries, offset, limit, artists):
    ids = " ".join("wd:" + c for c in countries)
    query = f"""SELECT DISTINCT ?w WHERE {{
        {{ VALUES ?c {{ {ids} }} ?w wdt:P495 ?c }}
        UNION {{ VALUES ?c {{ {ids} }} ?w wdt:P1071 ?c }}
        UNION {{ VALUES ?c {{ {ids} }} ?a wdt:P27 ?c . ?w wdt:P170 ?a }}
        ?w wdt:P195 ?m; wdt:P31 wd:Q3305213; wdt:P18 ?i;
           wdt:P170 ?a; wdt:P571 ?d. ?a wdt:P570 ?death .
        FILTER(YEAR(?death)<1956 && YEAR(?d)<1930)
    }} ORDER BY ?w LIMIT {limit} OFFSET {offset}"""

    if artists:
        query = creator_query(countries) + f" LIMIT {limit} OFFSET {offset}"
    result = get(endpoint + urlencode(dict(format="json", query=query)))
    return [r["w"]["value"].split("/")[-1] for r in result["results"]["bindings"]]


def page(endpoint, countries, offset, size, artists=False):
    limit = size * 12
    start, index = divmod(offset, limit)
    records = batch(endpoint, countries, start * limit, limit, artists)
    return records[index:index + size]
