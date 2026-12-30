from .catalog import catalog
from .select_art import place,clean,acceptable
from .questions import artist,CLUES
from .check import read
from .publish import ROOT

def evidence(row,x):
    r=row['reveal']
    im=row['image']
    kind=row['tags'][1]
    answers={o['id']:o['text'] for o in row['options']}
    answer=answers[row['correct_option_id']]
    note=r['story']
    if not acceptable(x) or note not in clean(x[r['field']]):return False
    if len(answers)!=4 or len(set(answers.values()))!=4:return False
    if (r['work'],r['artist'],r['method'],r['date'],r['culture'])!=(
        clean(x['title']),artist(x),clean(x['technique']),x['creation_date'],x['culture'][0]):return False
    if not im['source_page_url']==x['url']==r['sources'][0]['url']:return False
    if im['source_file_url']!=x['images']['web']['url'] or im['license']!='CC0-1.0':return False
    if kind=='missing':return row['question'].replace('____',answer)==note
    if kind=='detail':
        return (answer.lower() in note.lower() and
                [row['question'],answer,*list(answers.values())[1:]]==CLUES.get(x['id']))
    if kind=='surface':
        support=x['technique'].lower().split(' on ',1)[-1].split(',')[0]
        return support.removeprefix('a ').removeprefix('sized ').removeprefix('laid ').split()[0]==answer
    return answer=={'artist':artist(x),'title':clean(x['title']),'culture':place(x)}.get(kind)

def audit(rows,records):
    sources={'cma:'+str(x['id']):x for x in records}
    checked=0
    for row in rows:
        if not (row.get('entity_id') or '').startswith('cma:'):continue
        x=sources.get(row['entity_id'])
        if not x or not evidence(row,x):raise ValueError(row['entity_id'])
        checked+=1
    print('Museum records checked:',checked)

if __name__=='__main__':audit(read(ROOT),catalog())
