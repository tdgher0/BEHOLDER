from hashlib import sha256
from PIL import Image
import imagehash
from .questions import artist
from .india import caption
from .select_art import clean,place,story

def make(x,path,question,now):
    kind,prompt,answers=question
    field,note=story(x)
    with Image.open(path) as im:
        width,height=im.size
        phash=str(imagehash.phash(im))
    digest=sha256(path.read_bytes()).hexdigest()
    name=artist(x)
    work=clean(x['title'])
    medium=clean(x['technique'])
    source=dict(url=x['url'],title='Cleveland Museum of Art',retrieved_at=now)
    credit=f'{work} — {name}. Cleveland Museum of Art, CC0.'
    image=dict(path=f'media/{digest}.webp',sha256=digest,phash=phash,width=width,height=height,
        attribution=credit,creator=name,alt=f'{work}, {medium}',license='CC0-1.0',
        license_url='https://creativecommons.org/publicdomain/zero/1.0/',
        source_page_url=x['url'],source_file_url=x['images']['web']['url'],
        changes='Resized and converted to WebP.')
    reveal=dict(work=caption(x),artist=name,creator=name,title=work,date=x['creation_date'],
        method=medium,story=note,sources=[source],culture=x['culture'][0],field=field)
    options=[dict(id=k,text=t) for k,t in zip('abcd',answers)]
    key='cma:'+str(x['id'])
    return dict(id=sha256(key.encode()).hexdigest()[:24],entity_id=key,schema_version=1,
        status='approved',category='art',tags=['painting',kind],question=prompt,
        correct_option_id='a',options=options,image=image,reveal=reveal,curiosity_score=80,
        verified_at=now)
