"""Validate production content and the latest scheduled release."""
import json
import hashlib
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.request import Request, urlopen

SITE = "https://beholderart.pages.dev/"


def load(path):
    agent = "BEHOLDER/1.0 (+https://github.com/tdgher0/BEHOLDER)"
    request = Request(SITE + path, headers={"User-Agent": agent})
    with urlopen(request, timeout=25) as response:
        return response.read()


def production():
    if b"BEHOLDER" not in load(""):
        raise ValueError("Missing gallery")
    manifest = json.loads(load("content/manifest.json"))
    expected = Path("web/gallery/content/manifest.json")
    if manifest != json.loads(expected.read_bytes()):
        raise ValueError("Production differs from the published collection")
    pack = manifest["packs"][-1]
    raw = load("content/" + pack["path"])
    if hashlib.sha256(raw).hexdigest() != pack["checksum"]:
        raise ValueError("Bad production pack")
    image = json.loads(raw)[0]["image"]
    if hashlib.sha256(load("content/" + image["path"])).hexdigest() != image["sha256"]:
        raise ValueError("Bad production image")
    print("Live gallery:", manifest["content_version"])


def scheduled():
    stamp = json.loads(Path("exhibition/schedule.json").read_bytes())
    today = datetime.now(timezone.utc).date()
    first = today.replace(day=1)
    if today.day <= 3:
        first = (first - timedelta(days=1)).replace(day=1)
    if not stamp or not first <= date.fromisoformat(stamp["day"]) <= today:
        raise ValueError("Missing scheduled release for the monthly deadline")


if __name__ == "__main__":
    production()
    scheduled()
