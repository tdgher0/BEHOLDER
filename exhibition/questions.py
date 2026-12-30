import re, random
from pathlib import Path
from .select_art import clean, place, story

CLUES={int(i):v for i,*v in (s.split('|') for s in Path(__file__).with_name('clues.tsv').read_text(encoding='utf8').splitlines())}
GROUPS=[
 'blue red green yellow white black purple pink orange brown',
 'horse dog bird lion tiger elephant dragon fish deer monkey cat ox cow',
 'flowers birds animals trees mountains clouds dragons horses figures',
 'silver gold copper iron bronze pearl coral ivory marble',
 'silk cotton linen wood paper canvas bark parchment',
 'winter summer spring autumn', 'mother father sister brother daughter son wife husband',
 'poet painter teacher physician merchant general monk emperor king prince scholar',
 'sword bow arrow staff crown mirror book flute fan brush flower',
 'Paris London Rome Venice Florence Madrid Beijing Kyoto Amsterdam',
 'portrait landscape miniature drawing photograph print engraving',
 'love wisdom wealth power peace prosperity purity immortality',
 'one two three four five six seven eight nine ten twelve',
 'left right upper lower', 'tree river mountain lake garden palace temple forest',
 'China Korea Japan India France Italy Spain England Germany Egypt',
 'Buddha Shiva Vishnu Krishna Brahma', 'Mary Joseph John Peter Paul',
 'ink oil watercolor tempera charcoal chalk graphite',
 'Dutch French German Italian Spanish English Japanese Chinese Korean Indian',
 'sun moon sky earth sea', 'golden white blue red green black',
 'church chapel cathedral monastery palace castle temple',
 'silk velvet satin linen cotton wool', 'death marriage birth coronation victory',
]
def artist(x):
    people=[p for p in x.get('creators') or [] if p.get('role')=='artist' and p.get('name')]
    if len(people)!=1:return 'See museum record' if people else 'Unknown artist'
    p=people[0]
    return clean((p.get('qualifier') or '')+' '+p['name'])

def quiz(x,pool):
    rng=random.Random(x['id'])
    field,note=story(x)
    if x['id'] in CLUES:
        q,answer,*alts=CLUES[x['id']]
        if answer.casefold() in note.casefold():return 'detail',q,[answer,*alts]
    from .generate import generate
    return generate(x,pool,rng,note)
