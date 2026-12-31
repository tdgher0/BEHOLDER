from collections import defaultdict
from .narrative import HISTORY, pair
from .questions import artist, CLUES
from .select_art import acceptable, place
import re

SCENE = re.compile(
    r'\b(?:mountain|landscape|battle|ocean|sea|krishna|shiva|legend|hunt|storm|'
    r'temple|river|night|moon|snow|sunset|sunrise|dream|dawn|lovers|miracle|'
    r'garden|music|dance|goddess|journey|fire|ruins|festival|death|waterfall)\b', re.I)


def priority(record):
    lead, detail = pair(record)
    weight = min(5, len(set(HISTORY.findall(lead + ' ' + detail))))
    if record['id'] in CLUES:
        weight += 7
    if SCENE.search(record['title']):
        weight += 5
    if 'portrait of a ' in record['title'].lower():
        weight -= 3
    return weight, len(lead + detail), -record['id']


def ranked(records):
    regions = defaultdict(list)
    for record in records:
        if acceptable(record) and pair(record) and len(artist(record)) <= 36:
            regions[place(record)].append(record)
    for region in regions.values():
        region.sort(key=priority)
    while any(regions.values()):
        for region in regions.values():
            if region:
                yield region.pop()
