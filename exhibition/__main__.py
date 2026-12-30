import argparse,collections
from datetime import datetime,timezone
from .catalog import catalog
from .select_art import balanced,story
from .media import batches
from .questions import quiz,artist
from .rounds import make
from .check import read,verify
from .publish import publish,ROOT

def run(limit):
    old=list(read(ROOT))
    used={r['image']['source_page_url'] for r in old}
    notes={r['reveal']['story'] for r in old}
    hashes=[int(r['image']['phash'],16) for r in old]
    from .audit import audit
    records=list(catalog())
    audit(old,records)
    pool=list(balanced(records))
    now=datetime.now(timezone.utc).isoformat()
    rows=[]
    candidates=[x for x in pool if x['url'] not in used and story(x)[1] not in notes]
    for x,path in batches(candidates[:limit*2+20]):
        q=quiz(x,pool)
        if not path or not q or x['url'] in used or story(x)[1] in notes:continue
        if len(artist(x))>36 or len(q[1])>117:continue
        row=make(x,path,q,now)
        h=int(row['image']['phash'],16)
        if any((h^v).bit_count()<7 for v in hashes):continue
        verify(row,x,pool)
        used.add(x['url'])
        notes.add(story(x)[1])
        hashes.append(h)
        rows.append((row,path))
        if len(rows)>=limit:break
    print('New questions:',collections.Counter(r['tags'][1] for r,_ in rows))
    audit([r for r,_ in rows],records)
    if rows:publish(rows,now)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--add',type=int,default=20)
    args=parser.parse_args()
    if not 1<=args.add<=500:parser.error('Choose 1 to 500 paintings')
    run(args.add)
