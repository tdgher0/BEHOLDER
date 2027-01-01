"""Rotate through source pages without following arbitrary redirects."""
import json
from datetime import datetime, timezone
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from .publish import ROOT
HOSTS = {"clevelandart.org", "www.rijksmuseum.nl", "commons.wikimedia.org", "www.metmuseum.org"}


class Direct(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def status(url):
    target = urlsplit(url)
    if target.scheme != "https" or target.netloc not in HOSTS:
        return "unrecognized host"
    request = Request(url, headers={"User-Agent": "Beholder/1.0 (https://beholderart.pages.dev/)"})
    try:
        with build_opener(Direct).open(request, timeout=10) as response:
            return response.status
    except HTTPError as error:
        return error.code
    except OSError:
        return "unreachable"


def sample():
    rows = (r for p in (ROOT / "packs").glob("*.json") for r in json.loads(p.read_bytes()))
    links = sorted({r["image"]["source_page_url"] for r in rows})
    start = int(datetime.now(timezone.utc).timestamp() // 7200) * 4
    broken = set()
    for offset in range(min(4, len(links))):
        url = links[(start + offset) % len(links)]
        code = status(url)
        print("Citation", code, url)
        if code in (404, 410):
            broken.add(url)
        elif code != 200:
            print("::warning::Citation result inconclusive")
    if broken:
        raise ValueError(broken)


if __name__ == "__main__":
    sample()
