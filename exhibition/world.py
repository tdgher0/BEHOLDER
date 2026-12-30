import re,random
from .source import PD
from .select_art import clean

def draft(key,x):
    if not x or len(x['title'])>44 or len(x['artist'])>32 or len(x['date'])>18:return
    text=clean(x['note'])
    note=next((s for s in re.split(r'(?<=\.) (?=[A-Z])',text) if 68<=len(s)<=205),None) if len(text)>215 else text
    if not note or not note.endswith(('.','!','?')):return
    surface=re.fullmatch(r'oil on (canvas|panel|wood|copper|paper|oak)',x['medium'].lower())
    if not surface:return
    material=surface[1]
    others=['canvas','copper','paper','wood']
    if material=='oak':others.remove('wood')
    opts=[material]+[s for s in others if s!=material][:3]
    kind='surface'
    question='Which support lies beneath the layers of oil paint?'
    if int(key.split(':')[1])%2 and x['artist'].lower() not in x['title'].lower():
        peers=['Jan Steen','Frans Hals','Johannes Vermeer','Jan van Goyen'] if key.startswith('rijks') else [
            'John Singer Sargent','Mary Cassatt','Thomas Eakins','Winslow Homer']
        opts=[x['artist']]+[p for p in peers if p!=x['artist']][:3]
        question='Which artist painted this work?'
        kind='artist'
    return dict(work=x['title'],artist=x['artist'],creator=x['artist'],method=x['medium'],
        date=x['date'],story=note,title=x['title']),kind,question,opts
