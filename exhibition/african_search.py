from functools import lru_cache
from urllib.parse import urlencode
from .africa import CITIES, HISTORIC, SUBJECTS
from .source import get


@lru_cache(maxsize=4)
def discover_africa(endpoint, region, offset, limit):
    cities = " ".join("wd:" + q for q in sorted(CITIES))
    historical = " ".join("wd:" + q for q in sorted(HISTORIC))
    if region == SUBJECTS:
        paths = f"""{{ VALUES ?city {{ {cities} }} ?w wdt:P180 ?city }}
          UNION {{ VALUES ?city {{ {cities} }} ?person wdt:P19 ?city .
          ?w wdt:P180 ?person; wdt:P136 wd:Q134307 }}"""
    else:
        paths = f"""{{ VALUES ?city {{ {cities} }} ?w wdt:P1071 ?city }}
          UNION {{ VALUES ?state {{ {historical} }} ?w wdt:P495 ?state }}
          UNION {{ VALUES ?city {{ {cities} }} ?a wdt:P19 ?city . ?w wdt:P170 ?a }}"""
    query = f"""SELECT DISTINCT ?w WHERE {{
        {paths}
        ?w wdt:P195 ?m; wdt:P31 wd:Q3305213; wdt:P18 ?i;
           wdt:P170 ?a; wdt:P571 ?d. ?a wdt:P570 ?death .
        FILTER(YEAR(?death)<1956 && YEAR(?d)<1930)
    }} ORDER BY ?w LIMIT {limit} OFFSET {offset}"""
    data = get(endpoint + urlencode(dict(query=query, format="json")))
    return [r["w"]["value"].split("/")[-1] for r in data["results"]["bindings"]]
