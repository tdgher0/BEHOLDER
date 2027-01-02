from .catalog import catalog
from .select_art import clean,acceptable
from .questions import artist
from .india import caption
from .story_questions import compose
from .check import read
from .publish import ROOT

def evidence(row,x):
    r=row['reveal']
    im=row['image']
    if not acceptable(x) or r["title"]!=clean(x["title"]):return False
    if (r['work'],r['artist'],r['method'],r['date'],r['culture'])!=(
        caption(x),artist(x),clean(x['technique']),x['creation_date'],x['culture'][0]):return False
    if not im['source_page_url']==x['url']==r['sources'][0]['url']:return False
    if im['source_file_url']!=x['images']['web']['url'] or im['license']!='CC0-1.0':return False
    expected=compose(x,x['title']+' '+artist(x))
    if not expected:return False
    question,choices,lead,detail=expected
    return (row['tags']==['painting','narrative'] and row['question']==question and
        row['correct_option_id']=='a' and len(set(v.casefold() for v in choices))==4 and
        row['options']==[dict(id=k,text=v) for k,v in zip('abcd',choices)] and
        r['story']==lead and r.get('detail')==detail and choices[0].casefold() in lead.casefold())

def failures(rows,records):
    sources={'cma:'+str(x['id']):x for x in records}
    for row in rows:
        if not (row.get('entity_id') or '').startswith('cma:'):continue
        x=sources.get(row['entity_id'])
        if not x or not evidence(row,x):
            yield row


def audit(rows, records):
    for row in failures(rows, records):
        raise ValueError(row["entity_id"])

if __name__=='__main__':audit(read(ROOT),catalog())
