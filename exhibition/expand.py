import argparse,json
from pathlib import Path
from datetime import datetime,timezone
from .international import create
from . import met,rijks,collections_api
from .publish import publish,ROOT
from .check import read
from requests import RequestException

def expand(count):
    rows=list(read(ROOT))
    now=datetime.now(timezone.utc).isoformat()
    used={(r.get('entity_id') or '').replace('featured:', 'met:') for r in rows}
    notes={r['reveal']['story'] for r in rows}
    hashes=[int(r['image']['phash'],16) for r in rows]
    prompts={r["question"] for r in rows}
    additions=[]
    state=Path('exhibition/cursors.json')
    cursors=json.loads(state.read_bytes()) if state.exists() else {}
    for museum,module in [('collection',collections_api),('rijks',rijks),('met',met)]:
        n=0
        ids,next_page=module.search(cursors.get(museum))
        for ident in ids:
            key=f'{museum}:{ident}'
            if key in used:continue
            try:
                x=module.lookup(ident)
                result=create(key,x,now) if x else None
            except (RequestException,AttributeError,KeyError,ValueError,IndexError,StopIteration,TypeError):
                continue
            if not result:continue
            row,path=result
            h=int(row['image']['phash'],16)
            if any((h^v).bit_count()<7 for v in hashes) or row['reveal']['story'] in notes:continue
            if row["question"] in prompts:continue
            prompts.add(row["question"])
            hashes.append(h)
            notes.add(row['reveal']['story'])
            used.add(key)
            additions.append(result)
            n+=1
            if museum!='collection' and n>=count:break
        if n<count:cursors[museum]=next_page
    if additions:publish(additions,now)
    state.write_text(json.dumps(cursors,sort_keys=True)+'\n',encoding='utf8')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--each',type=int,default=3)
    expand(p.parse_args().each)
