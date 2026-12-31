from datetime import datetime,timezone
from .linked_images import sources
from .media import download
from .publish import publish,ROOT
from .check import read
from .world import draft
from .source import PD
from .rounds import make
from .select_art import story
from hashlib import sha256
from PIL import Image
import imagehash

def create(key,x,now):
    result=draft(key,x)
    if not result:return
    r,kind,prompt,opts=result
    obj=dict(id=key,title=x['title'],culture=[x['museum']],technique=x['medium'],
        creation_date=x['date'],url=x['page'],images={'web':{'url':x.get('preview',x['image'])}},
        description=r['story'])
    path=download(obj)
    if not path or not story(obj):return
    row=make(obj,path,(kind,prompt,opts),now)
    im=row['image']
    if min(im['width'],im['height'])<410 or not .5<im['width']/im['height']<2:return
    im.update(source_file_url=x["image"],creator=x['artist'],license_url=x['rights'],
        license='Public-domain' if x['rights']==PD else 'CC0-1.0',
        attribution=f"{x['title']} — {x['artist']}. {x['museum']}.")
    r['sources']=[dict(title=x['museum'],url=x.get('source',x['page']),retrieved_at=now)]
    if key.startswith("linked:"):
        r.update(sources=sources(x,now), detail_index=x["detail_index"])
        im["source_revision"]=x["revision"]
    row.update(entity_id=key,id=sha256(key.encode()).hexdigest()[:24],reveal=r)
    return row,path
