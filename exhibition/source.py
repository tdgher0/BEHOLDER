import requests,time
from functools import lru_cache

CC0='https://creativecommons.org/publicdomain/zero/1.0/'
PD='https://creativecommons.org/publicdomain/mark/1.0/'
UA='BeholderArtGallery/1.0 (https://github.com/tdgher0/BEHOLDER)'

def get(url,headers=None):
    for attempt in range(3):
        r=requests.get(url,headers={'User-Agent':UA,**(headers or {})},timeout=30)
        if r.status_code==429 or r.status_code>=500:
            time.sleep(2**attempt)
            continue
        r.raise_for_status()
        return r.json()
    r.raise_for_status()
