from urllib.parse import urlencode
from .collections_api import API, eligible
from .holdings import prepare
from .linked_story import compose
from .painting import painting
from .source import PD, get


def catalogue(ids):
    prepare(ids)
    selected = {}
    for q in ids:
        item = painting(q)
        if item and (record := compose(q, item)):
            selected[q] = record
    names = sorted({x["file"] for x in selected.values()})
    files = {}
    for start in range(0, len(names), 10):
        titles = "|".join("File:" + name for name in names[start:start+10])
        params = dict(action="query", format="json", prop="imageinfo", iiurlwidth=1280,
                      iiprop="url|extmetadata|mime|size|sha1", titles=titles)
        pages = get(API + urlencode(params))["query"]["pages"]
        for p in pages.values():
            info = p.get("imageinfo", [{}])[0]
            if eligible(info) and not info["extmetadata"].get("Restrictions", {}).get("value"):
                files[p["title"][5:]] = info
    for q, item in selected.items():
        info = files.get(item["file"].replace("_", " "))
        if not info:
            continue
        yield q, dict(item, image=info["url"].split("?")[0], page=info["descriptionurl"],
                      preview=info["thumburl"], rights=PD, source=item["references"][0],
                      revision=info["sha1"])


def sources(item, now):
    return [dict(title="Wikidata · " + url.split("/")[-1], url=url, retrieved_at=now)
            for url in item["references"]]


def search_batch(discover, museum, offset, used, name):
    ids = discover(museum, offset)
    fresh = [q for q in ids if "linked:" + q not in used]
    from .worldwide import SEARCHES, matches as belongs
    matches = {q: item for q, item in catalogue(fresh)
               if (belongs(q, museum) if museum in SEARCHES else item["museum"] == name)}
    print(name, len(ids), "records,", len(matches), "eligible", flush=True)
    return ids, matches
