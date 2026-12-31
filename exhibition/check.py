from hashlib import sha256
import json

def verify(row,x,pool):
    from .audit import evidence
    if not evidence(row,x):
        raise ValueError(x['id'])

def read(root):
    m=json.loads((root/'manifest.json').read_bytes())
    seen=set()
    for p in m['packs']:
        data=(root/p['path']).read_bytes()
        rows=json.loads(data)
        if sha256(data).hexdigest()!=p['checksum'] or len(rows)!=p['count']:raise ValueError(p)
        for i,row in enumerate(rows):
            im=row['image']
            if row['id']!=p['ids'][i] or row['id'] in seen:raise ValueError(row['id'])
            seen.add(row['id'])
            digest=sha256((root/im['path']).read_bytes()).hexdigest()
            if digest!=im['sha256'] or digest!=p['image_hashes'][i]:raise ValueError(digest)
            yield row
