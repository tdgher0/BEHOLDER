from .metrics import report
from .rights import require,commons,international,cleveland,CC0
from .publish import ROOT
from .featured import verify_feature
from .check import read
from .audit import failures
from .catalog import catalog
from .reconcile import changes
from .repack import repack
from .rights import Unverified
from concurrent.futures import ThreadPoolExecutor

def verify():
    rows=list(read(ROOT))
    updates = {r["id"]: None for r in failures(rows, catalog())}
    updates.update(changes(rows))
    wiki=[]
    expected=set()
    with ThreadPoolExecutor(3) as pool:
        checks={}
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
                checks[pool.submit(international,r)] = r
            elif url.startswith('https://commons.wikimedia.org/wiki/File:'):wiki.append(r)
            elif url.startswith('https://clevelandart.org/art/'):checks[pool.submit(cleveland,im)] = r
            else:raise ValueError(url)
        if wiki:commons(wiki)
        for future, row in checks.items():
            try:
                future.result()
            except Unverified:
                updates[row["id"]] = None
    require(len(rows)==len(expected) and expected=={'media/'+p.name for p in (ROOT/'media').iterdir()},'media')
    rows = repack(rows, updates)
    report(rows)
    print('Verified images and source links:',len(rows))

if __name__=='__main__':verify()
