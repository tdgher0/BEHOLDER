import os
from datetime import datetime, timezone
from urllib.parse import urlencode
from requests import RequestException
from .collections_api import API, RECORDS, eligible, get


def candidates(category, day):
    params = dict(action="query", format="json", generator="search", gsrnamespace=6,
                  gsrsearch=f'deepcategory:"{category}"', gsrlimit=12,
                  prop="imageinfo", iiprop="url|extmetadata|mime|size", iiurlwidth=1280)
    count = dict(action="query", format="json", list="search", srnamespace=6,
                 srsearch=params["gsrsearch"], srlimit=1)
    total = min(9996, get(API + urlencode(count))["query"]["searchinfo"]["totalhits"])
    if not total:
        return
    params["gsroffset"] = (day % ((total + 11) // 12)) * 12
    query = get(API + urlencode(params)).get("query", {})
    known = {"File:" + item["file"] for item in RECORDS}
    for page in query.get("pages", {}).values():
        if page["title"] not in known and eligible(page.get("imageinfo", [{}])[0]):
            yield int(page["pageid"])


def report():
    day = datetime.now(timezone.utc).date().toordinal()
    lines = ["## Museum discoveries awaiting story and attribution review", ""]
    for category, museum in dict((r["category"], r["museum"]) for r in RECORDS).items():
        try:
            ids = list(candidates(category, day))
            links = [f"[{i}](https://commons.wikimedia.org/?curid={i})" for i in ids]
            result = " · ".join(links) or "No eligible images in this batch"
        except (KeyError, RequestException, ValueError):
            result = "Discovery unavailable"
        lines.append(f"- **{museum}** — {result}")
    print("\n".join(lines))
    if "GITHUB_STEP_SUMMARY" in os.environ:
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf8") as stream:
            print("\n".join(lines), file=stream)


if __name__ == "__main__":
    report()
