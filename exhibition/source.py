import requests,time
from urllib.parse import urlsplit

CC0='https://creativecommons.org/publicdomain/zero/1.0/'
PD='https://creativecommons.org/publicdomain/mark/1.0/'
UA='BeholderArtGallery/1.0 (https://github.com/tdgher0/BEHOLDER)'

def get(url, headers=None):
    host = urlsplit(url).hostname
    timeout = (8, 65 if host == "query.wikidata.org" else 30)
    for attempt in range(3):
        try:
            response = requests.get(url, headers={"User-Agent": UA, **(headers or {})},
                                    timeout=timeout)
            response.raise_for_status()
            return response.json()
        except requests.HTTPError as exc:
            status = exc.response.status_code
            if status not in (408, 429) and status < 500 or attempt == 2:
                raise
            reason = str(status)
            delay = exc.response.headers.get("Retry-After", "")
            if delay.isdigit() and int(delay) > 90:
                raise
        except (requests.Timeout, requests.ConnectionError, requests.JSONDecodeError) as exc:
            if attempt == 2:
                raise
            reason = type(exc).__name__
            delay = ""
        seconds = max(2 ** (attempt + 1), int(delay) if delay.isdigit() else 0)
        print(f"{host}: {reason}, retry {attempt + 1} in {seconds}s", flush=True)
        time.sleep(seconds)
