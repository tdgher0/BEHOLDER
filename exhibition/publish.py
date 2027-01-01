import json,shutil,random
from hashlib import sha256
from pathlib import Path
from .check import read

ROOT=Path('web/gallery/content')

def encode(value):
    return json.dumps(value,ensure_ascii=False,separators=(',',':')).encode()

def publish(rows, now, root=ROOT):
    path=root/'manifest.json'
    m=json.loads(path.read_bytes())
    random.Random(now).shuffle(rows)
    for row,source in rows:
        shutil.copyfile(source,root/row['image']['path'])
    for i in range(0,len(rows),25):
        group=[r for r,_ in rows[i:i+25]]
        body=encode(group)
        digest=sha256(body).hexdigest()
        file='packs/'+digest[:24]+'.json'
        (root/file).write_bytes(body)
        m['packs'].append(dict(path=file,checksum=digest,count=len(group),
            ids=[r['id'] for r in group],image_hashes=[r['image']['sha256'] for r in group]))
    m.update(generated_at=now,content_version=sha256(encode(m['packs'])).hexdigest()[:20])
    temp=path.with_suffix('.tmp')
    temp.write_bytes(encode(m))
    temp.replace(path)
    print('Verified gallery size:',len(list(read(root))))
