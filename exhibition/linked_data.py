import re
from urllib.parse import urlencode
from .source import get

API = "https://www.wikidata.org/w/api.php?"
ENTITIES = {}


def fetch(ids, labels=False):
    missing = sorted({q for q in ids if re.fullmatch(r"Q[1-9]\d*", q)
                      and (q not in ENTITIES or not labels and "claims" not in ENTITIES[q])})
    for start in range(0, len(missing), 40):
        params = dict(action="wbgetentities", format="json", languages="en|pt",
                      props="labels" if labels else "claims|labels",
                      ids="|".join(missing[start:start+40]))
        ENTITIES.update(get(API + urlencode(params))["entities"])


def values(q, prop):
    claims = ENTITIES.get(q, {}).get("claims", {}).get(prop, [])
    for claim in claims:
        if claim["rank"] == "deprecated" or "P1480" in claim.get("qualifiers", {}):
            continue
        value = claim["mainsnak"].get("datavalue", {}).get("value")
        if isinstance(value, dict):
            value = value.get("id") or value.get("time")
        if isinstance(value, str):
            yield value


def one(q, prop):
    items = set(values(q, prop))
    return items.pop() if len(items) == 1 else ""


def label(q, field="labels"):
    s = ENTITIES.get(q, {}).get(field, {}).get("en", {}).get("value", "")
    return s if re.fullmatch(r"[\w .,’'&():–—-]{2,95}", s) and "http" not in s else ""


def year(q, prop):
    dates = {int(d[1:5]) for d in values(q, prop) if re.match(r"^\+\d{4}-", d)}
    return dates.pop() if len(dates) == 1 else 0
