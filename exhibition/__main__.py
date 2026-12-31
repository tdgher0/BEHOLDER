import argparse
from datetime import datetime,timezone
from .catalog import catalog
from .audit import audit
from .selection import ranked
from .india import indian_record
from .story_questions import compose
from .media import batches
from .questions import artist
from .rounds import make
from .check import read,verify
from .publish import publish,ROOT
def run(limit):
    old=list(read(ROOT))
    used={r['image']['source_page_url'] for r in old}
    notes={r['reveal']['story'] for r in old}
    hashes=[int(r['image']['phash'],16) for r in old]
    records=list(catalog())
    audit(old,records)
    prompts={r["question"] for r in old}
    now=datetime.now(timezone.utc).isoformat()
    rows=[]
    questions={x['id']: (x, compose(x,x['title']+' '+artist(x)))
               for x in ranked(records) if x['url'] not in used}
    candidates=[x for x,q in questions.values() if q and len(q[0])<=117]
    for x,path in batches(sorted(candidates,key=indian_record,reverse=True)[:limit*2+20]):
        prompt,choices,lead,detail=questions[x['id']][1]
        if not path or prompt in prompts or lead in notes or x['url'] in used:continue
        row=make(x,path,('narrative',prompt,choices),now)
        row['reveal'].update(story=lead,detail=detail)
        row['reveal'].pop('field')
        h=int(row['image']['phash'],16)
        if any((h^v).bit_count()<7 for v in hashes):continue
        verify(row,x,records)
        used.add(x['url'])
        prompts.add(prompt)
        notes.add(lead)
        hashes.append(h)
        rows.append((row,path))
        if len(rows)>=limit:break
    audit([r for r,_ in rows],records)
    if rows:publish(rows,now)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--add',type=int,default=20)
    args=parser.parse_args()
    if not 1<=args.add<=500:parser.error('Choose 1 to 500 paintings')
    run(args.add)
