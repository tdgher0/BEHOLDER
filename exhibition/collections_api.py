import json
from functools import lru_cache
from pathlib import Path
from urllib.parse import urlencode
from .source import PD, get
from .artist_search import ARCHIVE, check_archive

RECORDS = json.loads(Path(__file__).with_name("collections.json").read_bytes())
API = "https://commons.wikimedia.org/w/api.php?"


@lru_cache(maxsize=1)
def images():
    params = dict(action="query", format="json", prop="imageinfo", iiurlwidth=1280,
                  iiprop="url|extmetadata|mime|size|sha1",
                  titles="|".join("File:" + r["file"] for r in RECORDS + ARCHIVE))
    pages = get(API + urlencode(params))["query"]["pages"]
    return {p["title"][5:]: p["imageinfo"][0] for p in pages.values() if p.get("imageinfo")}


def eligible(info):
    meta = info.get("extmetadata", {})
    return (meta.get("License", {}).get("value") == "pd"
            and meta.get("Copyrighted", {}).get("value") == "False"
            and info.get("mime") == "image/jpeg"
            and min(info["width"], info["height"]) >= 410
            and info["descriptionurl"].startswith("https://commons.wikimedia.org/wiki/File:")
            and info["url"].startswith("https://upload.wikimedia.org/wikipedia/commons/")
            and info["thumburl"].startswith(("https://upload.wikimedia.org/wikipedia/commons/",
                                             "https://thumb.wikimedia.org/wikipedia/commons/")))


def search(cursor=None):
    return [r["id"] for r in RECORDS + ARCHIVE], None


def lookup(key):
    item = next(r for r in RECORDS + ARCHIVE if r["id"] == key)
    info = images().get(item["file"], {})
    if eligible(info) and (item not in ARCHIVE or check_archive(item, info)):
        return dict(item, page=info["descriptionurl"], image=info["url"].split("?")[0],
                    preview=info["thumburl"], rights=PD)
