import re
from .questions import GROUPS, artist
from .select_art import place,clean

def generate(x,pool,rng,note):
    title=clean(x['title'])
    groups=GROUPS.copy()
    rng.shuffle(groups)
    if len(note)<=117:
        for group in groups:
            words=group.split()
            match=re.search(r'\b('+'|'.join(words)+r')\b',note,re.I)
            if not match or match[0].lower() in {"one","portrait","john","right","left","two","upper","lower"} or match[0].lower() in title.lower().split():continue
            if match[0].isupper() or match[0].istitle() and match.start()>0 and words[0].islower():continue
            other=[w for w in words if w.lower() not in note.lower()]
            if len(other)>=3:
                q=note[:match.start()]+'____'+note[match.end():]
                return 'missing',q,[match[0],*rng.sample(other,3)]
    choices=[]
    support=re.search(r'\bon (?:a |sized |laid )?(silk|paper|wood|canvas|copper|cotton|bark|ivory)\b',x['technique'],re.I)
    if support:
        choices.append(('surface','Which surface did the artist paint on?',support[1].lower(),
            'silk paper wood canvas copper cotton ivory'.split()))
    origin=place(x)
    if origin in 'China Japan Korea France England India Italy Spain Germany Austria Netherlands Tibet Nepal Flanders Egypt Denmark Sweden Scotland Belgium'.split()+['United States']:
        choices.append(('culture','Which place does the museum associate with this painting?',origin,
            ['Japan','India','France','Korea','China','Italy','Spain','England','Netherlands','United States']))
    if artist(x) not in ['Unknown artist','See museum record'] and len(artist(x))<32:
        peers=[artist(y) for y in pool if place(y)==origin and len(artist(y))<32 and artist(y) not in ['Unknown artist','See museum record']]
        choices.append(('artist','Whose name does the museum associate with this work?',artist(x),peers))
    if len(title)<=39 and 'portrait' not in title.lower():
        choices.append(('title','Which title belongs to this painting?',title,
            [clean(y['title']) for y in pool if len(y['title'])<=39 and 'portrait' not in y['title'].lower()]))
    rng.shuffle(choices)
    for kind,q,answer,options in choices:
        others=sorted({v for v in options if answer.lower() not in v.lower() and v.lower() not in answer.lower()})
        if len(others)>=3:return kind,q,[answer,*rng.sample(others,3)]
