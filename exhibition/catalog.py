import json, time, requests
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

CACHE = Path('.cache/art')
API = 'https://openaccess-api.clevelandart.org/api/artworks/'
FIELDS = ('id,title,accession_number,creation_date,creators,culture,technique,images,'
          'description,did_you_know,share_license_status,url,type,department,creation_date_latest')

def fetch(start):
    path = CACHE / f'{start}.json'
    if not path.exists() or time.time()-path.stat().st_mtime > 86400:
        for attempt in range(4):
            try:
                r = requests.get(API, params=dict(type='Painting',cc0=1,has_image=1,
                    limit=100,skip=start,fields=FIELDS),timeout=45)
                r.raise_for_status()
                page = r.json()
                assert 'data' in page
                path.with_suffix('.tmp').write_bytes(r.content)
                path.with_suffix('.tmp').replace(path)
                break
            except (requests.RequestException, ValueError) as exc:
                if attempt==3: raise
                time.sleep(2**attempt)
    return json.loads(path.read_bytes())

def catalog():
    CACHE.mkdir(parents=True,exist_ok=True)
    total=fetch(0)['info']['total']
    with ThreadPoolExecutor(3) as pool:
        for page in pool.map(fetch,range(0,total,100)):
            yield from page['data']

if __name__=='__main__':
    print(len(list(catalog())))
