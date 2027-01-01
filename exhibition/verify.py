from .metrics import report
from .rights import require,commons,international,cleveland,CC0
from .publish import ROOT
from .featured import verify_feature
from .check import read
from .audit import audit
from .catalog import catalog
from .linked_images import catalogue
from concurrent.futures import ThreadPoolExecutor

def verify():
    rows=list(read(ROOT))
    audit(rows,catalog())
    linked={(r.get("entity_id") or "")[7:]:r for r in rows
            if (r.get("entity_id") or "").startswith("linked:")}
    ids=list(linked)
    for start in range(0,len(ids),24):
        batch=ids[start:start+24]
        fresh=dict(catalogue(batch))
        for q in batch:
            require(q in fresh,q)
            international(linked[q],fresh[q])
    wiki=[]
    expected=set()
    with ThreadPoolExecutor(3) as pool:
        checks=[]
        for r in rows:
            key=r.get('entity_id') or ''
            im=r['image']
            require(im['path']=='media/'+im['sha256']+'.webp',key)
            expected.add(im['path'])
            url=im['source_page_url']
            if key.startswith('cma:'):
                require(im['license_url']==CC0 and r['tags'][0]=='painting',key)
            elif key.startswith('linked:'):continue
            elif key.startswith('featured:'):
                verify_feature(r)
            elif key.startswith(('met:','rijks:','collection:')):
                checks.append(pool.submit(international,r))
            elif url.startswith('https://commons.wikimedia.org/wiki/File:'):wiki.append(r)
            elif url.startswith('https://clevelandart.org/art/'):checks.append(pool.submit(cleveland,im))
            else:raise ValueError(url)
        if wiki:commons(wiki)
        for future in checks:future.result()
    require(len(rows)==len(expected) and expected=={'media/'+p.name for p in (ROOT/'media').iterdir()},'media')
    report(rows)
    print('Verified images and source links:',len(rows))

if __name__=='__main__':verify()
