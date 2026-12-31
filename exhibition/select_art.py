import re, html, random
from .india import caption
from collections import defaultdict

def clean(text):
    return ' '.join(html.unescape(re.sub('<[^>]+>', '', text or '')).split())

def place(x):
    s=(x.get('culture','') or [''])[0].split(',')[0]
    return re.sub(r'^(?:Northern|Southern|Western|Eastern|Central|Northwestern|Mughal) ', '',s)

def story(x):
    for field in ('did_you_know','description'):
        s=clean(x.get(field))
        if len(s)>215:
            s=re.split(r'(?<=[a-z”])\. (?=[A-Z])',s)[0]+'.'
        if s.count(chr(34))%2==0 and s.count("“")==s.count("”") and 62<=len(s)<=215 and s[-1] in '.!?”' and not re.search(r'https|fig\.|\[|\]|\.\.',s):
            return field,s

def acceptable(x):
    if x['id'] in {172929,140155,129218,154262,128393,155860,135311,148369,173658,87891}:return False
    im=(x.get('images') or {}).get('web')
    if x['type']!='Painting' or x['share_license_status']!='CC0' or not im:return False
    if not im['url'].startswith('https://openaccess-cdn.clevelandart.org/'):return False
    if not x.get('url','').startswith('https://clevelandart.org/art/'):return False
    if not x.get('title') or not x.get('creation_date','') or not x.get('technique','') or not place(x):return False
    if not 1<=len(caption(x))<=55 or len(x.get('creation_date',''))>22 or not story(x):return False
    if re.search(r'still[ -]life|fragment|verso|^page|^folio|^leaf|^cover|^box|^frame|^tile|^bowl|^vase|^panel of|^fan |^album|^book |calligraphy|^text |^binding|^manuscript',x.get('title',''),re.I):return False
    return min(int(im['width']),int(im['height']))>=410 and .48<float(im['width'])/float(im['height'])<2

def balanced(records):
    groups=defaultdict(list)
    for x in sorted(records,key=lambda x:x['id']):
        if acceptable(x):groups[place(x)].append(x)
    rng=random.Random(4173)
    for g in groups.values():
        rng.shuffle(g)
        g.sort(key=lambda x:'portrait' in x.get('title','').lower())
    while any(groups.values()):
        for g in groups.values():
            if g:yield g.pop()
