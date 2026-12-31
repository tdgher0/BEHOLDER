from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
import requests, time, hashlib
from PIL import Image, ImageOps
from .catalog import CACHE
from .source import UA

def download(x):
    url=x['images']['web']['url']
    path=CACHE/(hashlib.sha256(url.encode()).hexdigest()+'.webp')
    if path.exists():return path
    CACHE.mkdir(parents=True,exist_ok=True)
    for attempt in range(3):
        try:
            target=url
            if url.startswith('https://images.metmuseum.org/CRDImages/'):
                target=url.replace('https://images.metmuseum.org/','https://images2.metmuseum.org/',1)
            with requests.get(target,headers={'User-Agent':UA},timeout=24,stream=True,allow_redirects=False) as r:
                r.raise_for_status()
                raw=r.raw.read(9000001)
                if len(raw)>9000000:return
            with Image.open(BytesIO(raw), formats=['JPEG']) as src:
                if src.width*src.height>18000000:return
                im=ImageOps.exif_transpose(src).convert('RGB')
                im.thumbnail((1152,1152),Image.Resampling.LANCZOS)
                im.info.clear()
                temp=path.with_suffix('.tmp')
                im.save(temp,'WEBP',quality=81)
                temp.replace(path)
            time.sleep(.15)
            return path
        except (requests.RequestException,OSError,ValueError):
            time.sleep(1+attempt)

def batches(records):
    with ThreadPoolExecutor(5) as pool:
        for start in range(0,len(records),20):
            batch=records[start:start+20]
            yield from zip(batch,pool.map(download,batch))
