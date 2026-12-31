import re
from .source import get,CC0,PD

SEARCH='https://data.rijksmuseum.nl/search/collection?type=painting&imageAvailable=true&material=oil+paint'

def english(items):
    return [v for v in items if any(l['id'].endswith('/300388277') for l in v.get('language',[]))]

def parse(x):
    types = (t for t in x['classified_as'] if isinstance(t, dict))
    notes = (n for t in types for n in t.get('notation', []) if isinstance(n, dict))
    if not any(n.get('@value') == 'painting' for n in notes):
        return
    subject=x['subject_of']
    if not any(t['id']==CC0 for s in subject for r in s.get('subject_to',[]) for t in r['classified_as']):return
    media=[o for s in subject for o in s.get('digitally_carried_by',[])]
    image=next(o for o in media if o['access_point'][0]['id'].startswith('https://iiif.micr.io/'))
    if {s.get('content') for s in image['referred_to_by']}!={PD}:return
    url=image['access_point'][0]['id']
    if not re.fullmatch(r'https://iiif\.micr\.io/[\w-]+/full/max/0/default.jpg',url):return
    page=next(o['access_point'][0]['id'] for o in media if o.get('format')=='text/html')
    if not page.startswith('https://www.rijksmuseum.nl/'):return
    prod=x['produced_by']
    if int(prod['timespan']['end_of_the_end'][:4])>1900:return
    names=[n['@value'] for p in prod['part'] for a in p.get('carried_out_by',[]) for n in a.get('notation',[]) if n['@language']=='en']
    if len(names)!=1:return
    title=english(x['identified_by'])[0]['content']
    date=english(prod['timespan']['identified_by'])[0]['content']
    medium=next(v['content'] for v in english(x['referred_to_by']) if v.get('content','').lower().startswith('oil on '))
    note=next(p['content'] for s in english(subject) for p in s.get('part',[]) if 'content' in p and len(p['content'])>60)
    return dict(title=title,artist=names[0],date=date,medium=medium,page=page,note=note,
                image=url.replace('/max/','/!1100,1100/'),rights=PD,museum='Rijksmuseum')

def lookup(key):
    return parse(get('https://id.rijksmuseum.nl/'+str(int(key)),{'Accept':'application/ld+json'}))

def search(cursor=None):
    url=cursor or SEARCH
    if url!=SEARCH and not url.startswith('https://data.rijksmuseum.nl/search/collection?'):raise ValueError('Invalid Rijksmuseum page')
    data=get(url)
    return [r['id'].split('/')[-1] for r in data['orderedItems']],data.get('next',{}).get('id')
