from .select_art import acceptable,place,clean,story
from .questions import artist,quiz
from hashlib import sha256
import json

def verify(row,x,pool):
    r=row['reveal']
    im=row['image']
    result=quiz(x,pool)
    if not acceptable(x) or not result:raise ValueError(x['id'])
    kind,prompt,answers=result
    checks=[
        im['source_page_url']==r['sources'][0]['url']==x['url'],
        im['source_file_url']==x['images']['web']['url'],
        (r['field'],r['story'])==story(x),r['story'] in clean(x[r['field']]),
        r['work']==clean(x['title']), r['date']==x['creation_date'], r['artist']==artist(x),
        r['method']==clean(x['technique']), r['culture']==x['culture'][0],
        row['question']==prompt,row['tags']==['painting',kind],
        row['options']==[dict(id=k,text=t) for k,t in zip('abcd',answers)],
        row['correct_option_id']=='a',len(set(a.casefold() for a in answers))==4,
        row['entity_id']=='cma:'+str(x['id']),im['license']=='CC0-1.0'
    ]
    if not all(checks):raise ValueError((x['id'],checks.index(False)))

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
